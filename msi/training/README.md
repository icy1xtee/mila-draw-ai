# Обучение LoRA на MSI

| Где | Что хранится |
| --- | --- |
| `msi/training/` | Версионируемые профили OneTrainer и порядок воспроизведения обучения |
| `content/datasets/` | Локальные копии изображений и подписи |
| `content/training/<прогон>/` | Конфиг конкретного запуска, манифест, логи, замеры, сравнения, кеш и состояние для возобновления |
| `content/training/<прогон>/dist/` | Локальные экспортированные веса новых прогонов |

Существующий прогон `content/training/mila-style-v1/` хранит финальные веса в
корне своей папки. Промежуточные веса лежат в `workspace/save/`, установленная
версия на 210 шагах находится в каталоге LoRA ComfyUI.

## Воспроизведение «Стиль Милы v1»

[Профиль](mila-style-v1.json) описывает три эпохи на WAI-Illustrious v17 при 1024 px.
[Технический профиль](wai-lora-smoke.json) использовался для проверки памяти.
Окружение и параметры первого запуска зафиксированы в [плане MSI](../../.agents/develop/msi/wai-lora-plan.md).

1. Подготовить `content/datasets/mila-style-v1/` с 105 PNG из
   `content/reference/mila-lora/`. Рабочие копии содержат исходные изображения
   целиком. OneTrainer генерирует одноимённые `.txt` через WD14
   (`scripts/generate_captions.py --model WD14_VIT_2 --device cpu --dtype FLOAT_32`,
   с `--sample-dir` на абсолютный путь к датасету и
   `--caption-prefix 'mila_render_style, '`). Проверить, что у каждого PNG
   есть непустая подпись с этим префиксом.
2. Из корня репозитория в PowerShell собрать конфиг с локальными путями. Для
   нового прогона команда создаёт отдельную папку с датой и временем.

   ```powershell
   $repoPath = (Resolve-Path -LiteralPath '.').Path
   $datasetPath = (Resolve-Path -LiteralPath 'content/datasets/mila-style-v1').Path
   $runName = 'mila-style-v1-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
   $runPath = Join-Path $repoPath "content/training/$runName"
   New-Item -ItemType Directory -Path $runPath -ErrorAction Stop | Out-Null
   New-Item -ItemType Directory -Path (Join-Path $runPath 'dist') -ErrorAction Stop | Out-Null

   $runConfig = Get-Content -Raw -Encoding UTF8 'msi/training/mila-style-v1.json' | ConvertFrom-Json
   $localSettings = @{
       base_model_name = 'C:/AI/ComfyUI/ComfyUI/models/checkpoints/WAI-Nsfw-Illustrious-17.safetensors'
       workspace_dir = Join-Path $runPath 'workspace'
       cache_dir = Join-Path $runPath 'cache'
       output_model_destination = Join-Path $runPath 'dist/mila-style-v1.safetensors'
       concepts = @(@{
           name = 'Mila original drawings'
           path = $datasetPath
           seed = 1731
           text = @{ prompt_source = 'sample' }
       })
   }
   foreach ($setting in $localSettings.GetEnumerator()) {
       $runConfig | Add-Member -NotePropertyName $setting.Key -NotePropertyValue $setting.Value
   }
   $configPath = Join-Path $runPath 'config.json'
   [IO.File]::WriteAllText($configPath, ($runConfig | ConvertTo-Json -Depth 10),
       [Text.UTF8Encoding]::new($false))
   ```

3. Освободить GPU от генераций и запустить OneTrainer из его каталога, используя
   `$configPath` из предыдущего шага.

   ```powershell
   Push-Location -LiteralPath 'C:/AI/OneTrainer'
   try {
       & './venv/Scripts/python.exe' './scripts/train.py' `
           --preset-path 'training_presets/SDXL/#sdxl 1.0 LoRA.json' --config-path $configPath 2>&1 |
           Tee-Object -FilePath (Join-Path $runPath 'train.log')
       if ($LASTEXITCODE -ne 0) { throw "OneTrainer завершился с кодом $LASTEXITCODE" }
   } finally {
       Pop-Location
   }
   ```
