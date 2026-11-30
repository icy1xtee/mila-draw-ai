"""Codex CLI integration for the prompt helper, image descriptions and character ideas."""

import asyncio
import json
import logging
import os
import shutil
import time
from pathlib import Path
from tempfile import TemporaryDirectory

from . import catalog, config, tasks

log = logging.getLogger("mila.codex")

_running = asyncio.Semaphore(2)  # 16 GB RAM: at most two Codex processes at once
_background = set()


def available():
    return shutil.which(config.CODEX_BIN) is not None


def _render(template_name, **values):
    text = (config.CODEX_DIR / template_name).read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace("{" + key + "}", str(value))
    return text


async def run_codex(prompt, images=(), timeout=300):
    """Return the final message from the installed Codex CLI."""
    exe = shutil.which(config.CODEX_BIN)
    if not exe:
        raise RuntimeError("Codex CLI не найден на MSI")
    args = [exe, "-a", "never", "exec", "--ignore-user-config", "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only", "--disable", "shell_tool",
            "-c", 'web_search="disabled"', "--color", "never"]
    if config.CODEX_MODEL:
        args += ["--model", config.CODEX_MODEL]
    for image in images:
        args += ["--image", str(image)]
    env = {key: value for key, value in os.environ.items()
           if not key.startswith("STUDIO_") and key not in {"OPENAI_API_KEY", "CODEX_API_KEY"}}
    started = time.monotonic()
    async with _running:
        with TemporaryDirectory(prefix="mila-codex-") as workdir:
            reply = Path(workdir) / "reply.txt"
            process = await asyncio.create_subprocess_exec(
                *args, "--output-last-message", str(reply), "-", cwd=workdir, env=env,
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.PIPE)
            try:
                _, err = await asyncio.wait_for(process.communicate(prompt.encode("utf-8")), timeout)
            except (asyncio.TimeoutError, asyncio.CancelledError) as e:
                if process.returncode is None:
                    process.kill()
                    await process.wait()
                if isinstance(e, asyncio.CancelledError):
                    raise
                raise RuntimeError(f"Codex не ответил за {timeout} с") from e
            if process.returncode or not reply.is_file():
                if any(marker in err.lower() for marker in (b"401 unauthorized", b"not logged in",
                                                            b"missing bearer", b"missing api key")):
                    raise RuntimeError("На MSI нужно выполнить codex login")
                log.warning("Codex CLI failed (exit %s)", process.returncode)
                raise RuntimeError(f"Codex CLI завершился с кодом {process.returncode}")
            result = reply.read_text(encoding="utf-8")
    return result, {"seconds": round(time.monotonic() - started, 1)}


def _json_answer(text):
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start:end + 1])


# --- picture description ----------------------------------------------------------------------


def describe_later(rel_path):
    """Start describing a picture in the background (the page polls the task)."""
    tasks.set_analysis(rel_path, {"status": "pending"})
    job = asyncio.get_running_loop().create_task(describe(rel_path))
    _background.add(job)
    job.add_done_callback(_background.discard)


async def describe(rel_path):
    image = tasks.resolve(rel_path)
    try:
        result, info = await run_codex(_render("describe.md", file=image.name), (image,), timeout=240)
        data = _json_answer(result)

        def tag_list(value):
            if isinstance(value, list):
                value = ", ".join(map(str, value))
            return ", ".join(dict.fromkeys(t.strip() for t in str(value or "").split(",") if t.strip()))

        tasks.set_analysis(rel_path, {
            "status": "done", "description": str(data.get("description", "")).strip(),
            # tags = what is in the picture (go to the prompt with «＋ все теги»);
            # medium = how it is made (sketch, monochrome…): describes the input, not the wish.
            "tags": tag_list(data.get("tags")), "medium": tag_list(data.get("medium")), **info})
    except Exception as e:  # never break the page: show the error next to the picture
        log.warning("describe %s failed: %s", rel_path, e)
        try:
            tasks.set_analysis(rel_path, {"status": "error", "message": str(e)[:300]})
        except OSError:  # the task was deleted meanwhile
            pass




# --- assistant: wish → prompt, negative, settings, tip -----------------------------------------

FORMATS = {
    "tags": (
        "Теги Danbooru по-английски через запятую: нижний регистр, пробелы вместо "
        "подчёркиваний. Каждую мысль — тегом; что тегом не передать — короткой английской "
        "фразой через запятую."
    ),
    "flux": (
        "Обычные английские предложения, коротко и прямо, в том порядке, в каком мысли идут "
        "в пожелании."
    ),
}
MODES = {
    "text": "без картинки — модель рисует с нуля по промпту.",
    "img2img": ("img2img — модель перерисовывает первую прикреплённую картинку; насколько "
                "сильно — решает «сила изменений» (denoise)."),
    "edit": ("с референсами — модель видит все прикреплённые картинки и рисует новую по "
             "инструкции."),
}
MODE_RULES = {
    "text": "",
    "img2img": (
        "- Модель перерисовывает картинку и не понимает команд: промпт описывает весь результат "
        "целиком. Возьми теги содержания из описания картинки (теги техники исходника — sketch, "
        "monochrome, lineart и т. п. — только если пожелание просит их оставить) и добавь "
        "изменения из пожелания как описание результата: «red hair», а не «make the hair red»."
    ),
    "edit": (
        "- Пиши как инструкцию: что изменить и что оставить как есть.\n"
        "- Модель видит картинки как <ref_image_0>, <ref_image_1> и так далее, в порядке "
        "прикрепления. Если пожелание говорит о картинке («эта заколка», «на фото», «мой "
        "набросок», «вторая картинка»), пиши вместо этого <ref_image_N>."
    ),
}
NEGATIVE_RULES = {
    True: ("Только то, чего художница просит избежать («без шляпы», «не надо фона»), — тегами "
           "по-английски. Если ничего такого нет — пустая строка. Стандартный негатив модели "
           "добавляется сам, не повторяй его."),
    False: ("Эта модель негатив не понимает: \"negative\" — пустая строка. Если художница просит "
            "чего-то избежать — опиши в промпте, что должно быть вместо."),
}
SETTING_LIMITS = {"steps": (int, 1, 60), "cfg": (float, 0, 15), "denoise": (float, 0.05, 1.0),
                  "count": (int, 1, 4)}


def _help():
    try:
        return json.loads(config.HELP.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _model_notes(key, model, mode):
    """What Codex needs to know about the model to advise on settings."""
    params = (mode == "edit" and model.get("edit_params")) or model["params"]
    lines = [f"Стандартные настройки: шагов {params['steps']}, CFG {params['cfg']}, "
             f"сэмплер {params['sampler']}, планировщик {params['scheduler']}."]
    help_ = _help()
    family = help_.get("families", {}).get(model["family"], {})
    section = family.get("text" if mode == "text" else "picture", {})
    if section.get("how"):
        lines.append(section["how"])
    for name in ("steps", "cfg", "denoise", "sampler"):
        note = help_.get("settings", {}).get(name, {}).get("models", {}).get(key)
        if note and (name != "denoise" or mode == "img2img"):
            lines.append(f"{name}: {note}")
    lines += help_.get("models", {}).get(key, [])
    return " ".join(lines)


def _clean_settings(raw, model, mode):
    result = {}
    if not isinstance(raw, dict):
        return result
    for name, (kind, low, high) in SETTING_LIMITS.items():
        if name not in raw or raw[name] in (None, ""):
            continue
        if name == "denoise" and mode != "img2img":
            continue
        params = (mode == "edit" and model.get("edit_params")) or model["params"]
        if name == "cfg" and params.get("cfg") == 1:  # distilled model: CFG stays 1
            continue
        try:
            value = kind(raw[name])
        except (TypeError, ValueError):
            continue
        if low <= value <= high:
            result[name] = round(value, 2) if kind is float else value
    return result


async def assistant(wish, key, model, mode, pictures, preset, settings):
    """Mila's own words → {prompt, negative, settings, tip}.

    pictures: [{description, tags, medium}] of the attached pictures (Codex's descriptions);
    preset: the chosen preset or None; settings: what is set now ({steps, cfg, denoise, count}).
    """
    tag_model = catalog.is_tag_model(model)
    fmt = FORMATS["tags" if tag_model else "flux"]
    if pictures:
        lines = []
        for n, p in enumerate(pictures):
            lines.append(f"{n + 1}) {p.get('description') or 'описания нет'}"
                         + (f" Теги: {p['tags']}." if p.get("tags") else "")
                         + (f" Техника: {p['medium']}." if p.get("medium") else ""))
        pictures_text = "\n" + "\n".join(lines)
    else:
        pictures_text = "нет"
    if preset:
        adds = preset.get("tags" if tag_model else "text") or ""
        preset_text = f"«{preset['title']}» — {preset.get('description', '')}" \
                      + (f" Сама добавляет к промпту: {adds}" if adds else "")
    else:
        preset_text = "нет (только промпт художницы)"
    negative_works = bool(model.get("negative_works", True))
    prompt = _render(
        "assistant.md", model_title=model.get("title", key), model_notes=_model_notes(key, model, mode),
        mode=MODES[mode], preset=preset_text, pictures=pictures_text,
        settings=json.dumps(settings, ensure_ascii=False), format=fmt,
        mode_rule=MODE_RULES[mode], negative_rule=NEGATIVE_RULES[negative_works], wish=wish.strip())
    result, info = await run_codex(prompt, timeout=120)
    try:
        data = _json_answer(result)
    except ValueError:
        raise RuntimeError("Codex ответил не в том формате, попробуйте ещё раз")
    return {
        "prompt": str(data.get("prompt") or "").strip(),
        "negative": str(data.get("negative") or "").strip() if negative_works else "",
        "settings": _clean_settings(data.get("settings"), model, mode),
        "tip": str(data.get("tip") or "").strip(),
        **info,
    }


# --- brainstorm: a photo → different character ideas -------------------------------------------


async def brainstorm(images, wish, count):
    """Pictures of one task + Mila's wish → {ideas: [{title, description, tags, text}]}."""
    paths = [tasks.resolve(i) for i in images]
    folder = paths[0].parent
    if any(p.parent != folder for p in paths):
        raise ValueError("Картинки должны быть из одной задачи")
    files = ", ".join(p.name for p in paths)
    result, info = await run_codex(
        _render("brainstorm.md", files=files, count=count, wish=(wish or "").strip() or "—"),
        paths, timeout=300)
    try:
        data = _json_answer(result)
    except ValueError:
        raise RuntimeError("Codex ответил не в том формате, попробуйте ещё раз")
    ideas = []
    for idea in data.get("ideas") or []:
        if not isinstance(idea, dict):
            continue
        clean = {k: str(idea.get(k) or "").strip() for k in ("title", "description", "tags", "text")}
        if clean["tags"] and clean["text"]:
            ideas.append(clean)
    if not ideas:
        raise RuntimeError("Codex не вернул идей, попробуйте ещё раз")
    return {"ideas": ideas[:count], **info}
