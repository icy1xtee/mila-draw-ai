param(
    [ValidateSet('Prepare', 'Latents', 'Text', 'Train')]
    [string]$Stage = 'Prepare',
    [switch]$FullDataset,
    [string]$Resume,
    [ValidateRange(1, 3)]
    [int]$Epochs = 3,
    [string]$OutputName
)

$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$runName = if ($FullDataset) { 'krea2-mila-v1' } else { 'krea2-smoke' }
$run = Join-Path $repo "content/training/$runName"
$inputPath = Join-Path $run 'samples'
$cache = Join-Path $run 'cache'
$dist = Join-Path $run 'dist'
$datasetConfig = Join-Path $run 'dataset.toml'
$trainer = 'C:/AI/musubi-tuner'
$vae = 'C:/AI/ComfyUI/ComfyUI/models/vae/qwen_image_vae.safetensors'
$raw = 'C:/AI/krea2-training-models/diffusion_models/krea2_raw_int8_convrot.safetensors'
$encoder = 'C:/AI/krea2-training-models/text_encoders/qwen3vl_4b_bf16.safetensors'

if ($Stage -eq 'Prepare') {
    $dataset = Join-Path $repo 'content/datasets/mila-style-v1'
    $pictures = @(Get-ChildItem -LiteralPath $dataset -File -Filter '*.png' | Sort-Object Name)
    if ($pictures.Count -lt 8) { throw 'Expected at least eight image-caption pairs' }
    New-Item -ItemType Directory -Force -Path $cache, $dist | Out-Null
    if ($FullDataset) {
        if ($pictures.Count -ne 105) { throw 'Expected 105 images for the full dataset' }
        foreach ($picture in $pictures) {
            if (-not (Test-Path -LiteralPath ([IO.Path]::ChangeExtension($picture.FullName, '.txt')) -PathType Leaf)) {
                throw "Missing caption for $($picture.Name)"
            }
        }
        $inputPath = $dataset
    } else {
        New-Item -ItemType Directory -Force -Path $inputPath | Out-Null
        for ($index = 0; $index -lt 8; $index++) {
            $picture = $pictures[[int][Math]::Floor($index * ($pictures.Count - 1) / 7)]
            $caption = [IO.Path]::ChangeExtension($picture.FullName, '.txt')
            Copy-Item -LiteralPath $picture.FullName, $caption -Destination $inputPath
        }
    }
    $imagesToml = $inputPath.Replace('\', '/')
    $cacheToml = $cache.Replace('\', '/')
    @"
[general]
resolution = [512, 512]
caption_extension = ".txt"
batch_size = 1
enable_bucket = true
bucket_no_upscale = true

[[datasets]]
image_directory = "$imagesToml"
cache_directory = "$cacheToml"
"@ | Set-Content -LiteralPath $datasetConfig -Encoding ASCII
    Write-Output "Prepared dataset for $runName"
    return
}

if (-not (Test-Path -LiteralPath $datasetConfig)) { throw 'Run Prepare first' }
if ($Resume) {
    if ($Stage -ne 'Train') { throw '-Resume requires -Stage Train' }
    $Resume = (Resolve-Path -LiteralPath $Resume).Path
}
$env:HF_HOME = Join-Path $repo 'content/training/krea2-smoke/hf'
$env:HF_HUB_DISABLE_TELEMETRY = '1'
$env:HF_HUB_OFFLINE = '1'
$env:PYTHONIOENCODING = 'utf-8'
$python = Join-Path $trainer '.venv/Scripts/python.exe'
Push-Location -LiteralPath $trainer
try {
    switch ($Stage) {
        'Latents' {
            & $python -B 'src/musubi_tuner/krea2_cache_latents.py' --dataset_config $datasetConfig --vae $vae --skip_existing
        }
        'Text' {
            & $python -B 'src/musubi_tuner/krea2_cache_text_encoder_outputs.py' --dataset_config $datasetConfig --text_encoder $encoder --batch_size 1 --device cpu --skip_existing
        }
        'Train' {
            $schedule = if ($FullDataset) {
                if (-not $OutputName) { $OutputName = 'mila-krea2-v1' }
                @('--max_train_epochs', "$Epochs", '--save_every_n_epochs', '1', '--save_state', '--output_name', $OutputName)
            } else {
                if (-not $OutputName) { $OutputName = 'mila-krea2-smoke' }
                @('--max_train_steps', '24', '--output_name', $OutputName)
            }
            if ($Resume) { $schedule += @('--resume', $Resume) }
            & $python -B -m accelerate.commands.launch --num_cpu_threads_per_process 1 --mixed_precision bf16 'src/musubi_tuner/krea2_train_network.py' --dit $raw --dataset_config $datasetConfig --convrot_int8 --sdpa --blocks_to_swap 24 --gradient_checkpointing --max_data_loader_n_workers 0 --optimizer_type adamw8bit --learning_rate 0.0001 --network_module networks.lora_krea2 --network_dim 8 --network_alpha 8 --seed 1731 --output_dir $dist @schedule
        }
    }
    if ($LASTEXITCODE -ne 0) { throw "Musubi Tuner $Stage exited with code $LASTEXITCODE" }
} finally {
    Pop-Location
}
