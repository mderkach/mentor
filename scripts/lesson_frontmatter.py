#!/usr/bin/env python3

from __future__ import annotations

import argparse
import graphlib
import json
import re
import sys
from pathlib import Path
from unicodedata import normalize
from urllib.parse import unquote, urlsplit


REPO_ROOT = Path(__file__).resolve().parents[1]
SECTION_DOMAINS = {
    "01-html": "html",
    "02-css": "css",
    "03-javascript": "javascript",
    "04-dom-и-browser": "dom-browser",
    "05-typescript": "typescript",
    "06-ui-frameworks": "ui-frameworks",
    "07-infrastructure": "infrastructure",
    "08-static-analysis": "static-analysis",
    "09-тестирование": "testing",
    "10-архитектура": "architecture",
    "11-безопасность": "security",
    "12-доступность": "accessibility",
    "13-performance": "performance",
    "14-soft-skills": "soft-skills",
}
SECTION_ID_PREFIXES = {
    "06-ui-frameworks": "ui",
    "07-infrastructure": "infra",
}
LEVEL_BY_FOLDER = {
    "00-zero": "zero",
    "10-intern": "intern",
    "20-junior": "junior",
    "30-middle": "middle",
    "40-senior": "senior",
    "50-electives": "middle",
}
LEVEL_LABELS = {
    "zero": "Нулевой блок",
    "intern": "Стажер",
    "junior": "Junior",
    "middle": "Middle",
    "senior": "Senior",
    "senior-plus": "Senior+",
}
VALID_LEVELS = set(LEVEL_LABELS)
FRONTMATTER_ORDER = [
    "id",
    "domain",
    "level",
    "title",
    "prerequisites",
    "skills",
    "outcomes",
    "tags",
    "practice_level",
]
FRONTMATTER_LIST_FIELDS = {"prerequisites", "skills", "outcomes", "tags"}
EDITORIAL_LIST_FIELDS = {"skills", "outcomes", "tags"}
TITLE_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
NUMBER_RE = re.compile(r"^(\d+(?:\.\d+)*)")
ITEM_RE = re.compile(r"^(?:[-*]|\d+\.)\s+(.*)$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def list_lesson_paths() -> list[Path]:
    paths: list[Path] = []
    for root in SECTION_DOMAINS:
        base = REPO_ROOT / root
        if base.is_symlink():
            raise ValueError(f"Раздел не может быть симлинком: {root}")
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            if is_lesson_path(path):
                if path.is_symlink() or not path.resolve().is_relative_to(REPO_ROOT):
                    raise ValueError(f"Ожидался обычный файл в репозитории: {repo_relative(path)}")
                paths.append(path)
    return sorted(paths, key=sort_key)


def is_lesson_path(path: Path) -> bool:
    if path.name == "README.md":
        return False

    relative_path = path.relative_to(REPO_ROOT)
    if relative_path.parts[0] not in SECTION_DOMAINS:
        return False

    lower_stem = path.stem.lower()
    if any(marker in lower_stem for marker in ("todo", "draft", "placeholder")):
        return False

    return any(part in LEVEL_BY_FOLDER for part in relative_path.parts[1:-1])


def sort_key(path: Path) -> tuple[str, tuple[int, ...], str]:
    relative_path = path.relative_to(REPO_ROOT)
    return (
        relative_path.parts[0],
        lesson_number_tuple(extract_number_from_path(path)),
        relative_path.as_posix(),
    )


def extract_number_from_path(path: Path) -> str:
    match = NUMBER_RE.match(path.stem)
    if not match:
        raise ValueError(f"Не удалось извлечь номер урока из пути: {path}")
    return match.group(1)


def lesson_number_tuple(number: str) -> tuple[int, ...]:
    return tuple(int(part) for part in number.split("."))


def repo_relative(path: Path) -> str:
    if path.is_absolute():
        return path.relative_to(REPO_ROOT).as_posix()
    return path.as_posix()


def split_markdown(path: Path, raw: str) -> tuple[str, str, str]:
    """Сохраняем исходные границы шапки и переводы строк при записи."""
    if not raw.startswith(("---\n", "---\r\n")):
        if raw.startswith("---\r"):
            raise ValueError(f"{repo_relative(path)}: неизвестный формат перевода строки")
        return "", "", raw
    end = re.search(r"\r?\n---\r?\n", raw)
    if not end:
        raise ValueError(f"{repo_relative(path)}: нет закрывающей строки frontmatter")
    return raw[:end.start()], end[0], raw[end.end():]


def load_markdown(path: Path) -> tuple[dict[str, object], str]:
    head, _, body = split_markdown(path, path.read_text(encoding="utf-8-sig"))
    try:
        frontmatter = parse_frontmatter(head[4:])
    except ValueError as error:
        raise ValueError(f"{repo_relative(path)}: {error}") from error
    return frontmatter, body


def parse_frontmatter(block: str) -> dict[str, object]:
    data: dict[str, object] = {}
    current_key: str | None = None

    for raw_line in block.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue

        if current_key and line.startswith("  - "):
            items = data.setdefault(current_key, [])
            if not isinstance(items, list):
                raise ValueError(f"Ожидался список у ключа {current_key}")
            items.append(parse_scalar(line[4:].strip()))
            continue

        match = re.match(r"^([a-zA-Z_][a-zA-Z0-9_-]*):(?:\s+(.*))?$", line)
        if not match:
            raise ValueError(f"Неподдерживаемая строка frontmatter: {line!r}")

        key, value = match.groups()
        if key in data:
            raise ValueError(f"Повтор поля {key}")
        if value is None or value == "":
            data[key] = []
            current_key = key
            continue

        data[key] = parse_scalar(value.strip())
        current_key = None

    return data


def parse_scalar(raw: str) -> object:
    if raw in {"[]", "{}"}:
        return json.loads(raw)
    if raw.startswith('"') and raw.endswith('"'):
        return json.loads(raw)
    if raw.startswith("'") and raw.endswith("'"):
        return raw[1:-1]
    if raw.startswith(('"', "'", "[", "{", "|", ">")) or ": " in raw or " #" in raw:
        raise ValueError(f"Используй строку в двойных кавычках: {raw!r}")
    return raw


def render_frontmatter(data: dict[str, object], fields=FRONTMATTER_ORDER) -> str:
    lines = ["---"]
    for key in fields:
        value = data.get(key, [] if key in FRONTMATTER_LIST_FIELDS else "")
        if key in FRONTMATTER_LIST_FIELDS:
            items = value if isinstance(value, list) else []
            if not items:
                lines.append(f"{key}: []")
                continue
            lines.append(f"{key}:")
            for item in items:
                lines.append(f"  - {json.dumps(str(item), ensure_ascii=False)}")
            continue

        lines.append(f"{key}: {json.dumps(str(value), ensure_ascii=False)}")

    lines.append("---")
    return "\n".join(lines)


def find_h1(body: str) -> str:
    for _, line in prose_lines(body):
        match = TITLE_RE.match(line)
        if match:
            return match.group(1).strip()
    raise ValueError("В уроке отсутствует H1")


def strip_numeric_prefix(value: str) -> str:
    return re.sub(r"^\d+(?:\.\d+)*\s+", "", value).strip()


def normalize_heading(raw_heading: str) -> str:
    heading = raw_heading.strip().lower().replace("ё", "е")
    heading = re.sub(r"^[^\wа-я]+", "", heading, flags=re.IGNORECASE)
    return heading


def find_section(body: str, aliases: tuple[str, ...]) -> str | None:
    lines = body.splitlines()
    collecting = False
    collected: list[str] = []

    for line in lines:
        if line.startswith("## "):
            heading = normalize_heading(line[3:])
            if collecting:
                break
            collecting = any(alias in heading for alias in aliases)
            continue

        if collecting:
            collected.append(line)

    if not collected:
        return None
    return "\n".join(collected).strip()


def first_nonempty_line(section: str | None) -> str | None:
    if not section:
        return None
    for line in section.splitlines():
        stripped = line.strip()
        if stripped:
            return stripped
    return None


def extract_list_items(section: str | None) -> list[str]:
    if not section:
        return []

    items: list[str] = []
    for line in section.splitlines():
        stripped = line.strip()
        match = ITEM_RE.match(stripped)
        if not match:
            continue
        item = clean_list_item(match.group(1))
        if is_placeholder_item(item):
            continue
        items.append(item)
    return items


def clean_list_item(value: str) -> str:
    cleaned = value.strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.rstrip(" ;.")


def is_placeholder_item(value: str) -> bool:
    candidate = value.strip().lower()
    return candidate in {"...", "todo", "todo:", "tbd", "-"}


def resolve_internal_link(source: Path, target: str) -> Path | None:
    if target.startswith(("http://", "https://", "#", "mailto:")):
        return None

    target_path = unquote(urlsplit(target).path)
    if not target_path.endswith(".md"):
        return None

    resolved = (source.parent / target_path).resolve()
    try:
        resolved.relative_to(REPO_ROOT)
    except ValueError:
        return None
    return resolved


def extract_internal_links(source: Path, text: str) -> list[Path]:
    result: list[Path] = []
    for raw_link in LINK_RE.findall(text):
        resolved = resolve_internal_link(source, raw_link)
        if resolved is not None:
            result.append(resolved)
    return result


def dedupe(values: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for value in values:
        if value in seen:
            continue
        seen.add(value)
        result.append(value)
    return result


def normalize_level(raw_level: str | None, path: Path) -> str:
    if raw_level:
        candidate = raw_level.strip().lower().replace("ё", "е")
        if "senior+" in candidate or "senior-plus" in candidate:
            return "senior-plus"
        if "senior" in candidate:
            return "senior"
        if "middle" in candidate:
            return "middle"
        if "junior" in candidate:
            return "junior"
        if "intern" in candidate or "стажер" in candidate:
            return "intern"
        if "нулевой блок" in candidate or "zero" in candidate:
            return "zero"

    relative = path.relative_to(REPO_ROOT)
    for part in reversed(relative.parts[:-1]):
        if part in LEVEL_BY_FOLDER:
            return LEVEL_BY_FOLDER[part]

    raise ValueError(f"Неизвестный уровень по пути: {repo_relative(path)}")


def generated_id(path: Path) -> str:
    root = path.relative_to(REPO_ROOT).parts[0]
    prefix = SECTION_ID_PREFIXES.get(root, SECTION_DOMAINS[root])
    track = path.parent.name
    number = extract_number_from_path(path)
    if (prefix, track) in {("ui", "vue"), ("ui", "core"), ("infra", "core")}:
        prefix += "-" + track
    if prefix == "infra" and track == "vcs" and number != "7.2":
        prefix = "infra-vcs"
    return f"{prefix}-{number}"


def path_key(path: Path) -> Path:
    return Path(normalize("NFC", str(path.resolve())))


def build_path_index(paths: list[Path]) -> dict[Path, str]:
    index: dict[Path, str] = {}
    for path in paths:
        existing, _ = load_markdown(path)
        existing_id = existing.get("id")
        if isinstance(existing_id, str) and existing_id.strip():
            index[path_key(path)] = existing_id.strip()
            continue
        index[path_key(path)] = generated_id(path)
    return index


def infer_prerequisites(path: Path, body: str, path_index: dict[Path, str], paths: list[Path]) -> list[str]:
    current_number = lesson_number_tuple(extract_number_from_path(path))
    section = find_section(body, ("что уже должно быть знакомо",))
    candidates: list[str] = []

    for linked in extract_internal_links(path, section or ""):
        linked_id = path_index.get(path_key(linked))
        if not linked_id:
            continue
        if lesson_number_tuple(extract_number_from_path(linked)) < current_number:
            candidates.append(linked_id)

    if candidates:
        return dedupe(candidates)

    previous = previous_lesson_in_folder(path, paths, path_index)
    if previous:
        return [previous]
    return []


def previous_lesson_in_folder(path: Path, paths: list[Path], path_index: dict[Path, str]) -> str | None:
    siblings = sorted(
        [item for item in paths if item.parent == path.parent and item != path],
        key=sort_key,
    )
    current_number = lesson_number_tuple(extract_number_from_path(path))
    previous: str | None = None

    for sibling in siblings:
        sibling_number = lesson_number_tuple(extract_number_from_path(sibling))
        if sibling_number < current_number:
            previous = path_index[path_key(sibling)]

    return previous


def infer_outcomes(body: str) -> list[str]:
    for aliases in (("что ты освоишь",), ("что нужно уметь",)):
        items = extract_list_items(find_section(body, aliases))
        if items:
            return items[:5]
    return []


def slugify(value: str) -> str:
    translit = str.maketrans(
        {
            "а": "a",
            "б": "b",
            "в": "v",
            "г": "g",
            "д": "d",
            "е": "e",
            "ё": "e",
            "ж": "zh",
            "з": "z",
            "и": "i",
            "й": "y",
            "к": "k",
            "л": "l",
            "м": "m",
            "н": "n",
            "о": "o",
            "п": "p",
            "р": "r",
            "с": "s",
            "т": "t",
            "у": "u",
            "ф": "f",
            "х": "h",
            "ц": "ts",
            "ч": "ch",
            "ш": "sh",
            "щ": "sch",
            "ъ": "",
            "ы": "y",
            "ь": "",
            "э": "e",
            "ю": "yu",
            "я": "ya",
        }
    )
    normalized = value.lower().translate(translit)
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    return re.sub(r"-{2,}", "-", normalized).strip("-")


def infer_fallback_skill(title: str, path: Path) -> list[str]:
    skill = slugify(strip_numeric_prefix(title))
    if skill:
        return [skill]
    return [f"lesson-{extract_number_from_path(path)}"]


def build_computed_metadata(path: Path, body: str, path_index: dict[Path, str]) -> dict[str, object]:
    domain = SECTION_DOMAINS[path.relative_to(REPO_ROOT).parts[0]]
    title = strip_numeric_prefix(find_h1(body))
    level_text = first_nonempty_line(find_section(body, ("уровень",))) if "## Уровень" in body.splitlines() else None
    level = normalize_level(level_text, path)

    return {
        "id": path_index[path_key(path)],
        "domain": domain,
        "level": level,
        "title": title,
        "skills": infer_fallback_skill(title, path),
        "outcomes": infer_outcomes(body),
        "tags": [domain],
        "practice_level": level,
    }


def sync_content(path: Path, path_index: dict[Path, str], paths: list[Path], rewrite: bool) -> str:
    existing, body = load_markdown(path)
    content = path.read_bytes().decode("utf-8")
    missing = [key for key in FRONTMATTER_ORDER if key not in existing]
    if not missing and not rewrite:
        return content

    # Работаем с исходными строками. Не сериализуем заново авторские поля и комментарии.
    values = build_computed_metadata(path, body, path_index)
    if "prerequisites" in missing:
        values["prerequisites"] = infer_prerequisites(path, body, path_index, paths)
    values["practice_level"] = existing.get("level", values["level"])
    bom = "\ufeff" if content.startswith("\ufeff") else ""
    raw = content[len(bom):]
    newline = "\r\n" if raw.partition("\n")[0].endswith("\r") else "\n"
    head, separator, rest = split_markdown(path, raw)
    if not separator:
        return bom + render_frontmatter(values).replace("\n", newline) + newline * 2 + raw
    if rewrite:
        for key in ("title", "domain", "practice_level"):
            if key in existing and existing[key] != values[key]:
                if not isinstance(existing[key], str) or not isinstance(values[key], str):
                    raise ValueError(f"{repo_relative(path)}: проверь поле {key}")
                line = f"{key}: {json.dumps(values[key], ensure_ascii=False)}"
                head = re.sub(rf"^{key}:[^\r\n]*", lambda _: line, head, flags=re.MULTILINE)
    if missing:
        extra = render_frontmatter(values, missing).splitlines()[1:-1]
        head += newline + newline.join(extra)
    return bom + head + separator + rest


def write_with_frontmatter(path: Path, metadata: dict[str, object], body: str) -> None:
    content = f"{render_frontmatter(metadata)}\n\n{body.lstrip(chr(10))}"
    path.write_text(content, encoding="utf-8")


def sync_files(rewrite_derived: bool, dry_run: bool) -> int:
    paths = list_lesson_paths()
    path_index = build_path_index(paths)
    edits = {}
    for path in paths:
        content = sync_content(path, path_index, paths, rewrite_derived)
        if path.read_bytes() != content.encode("utf-8"):
            edits[path] = content
    for path, content in edits.items():
        if not dry_run:
            path.write_bytes(content.encode("utf-8"))
        print(repo_relative(path))
    print(f"{'Будет изменено' if dry_run else 'Обновлено файлов'}: {len(edits)}")
    return 0


def validate_files() -> int:
    paths = list_lesson_paths()
    graph = {}
    all_ids: dict[str, Path] = {}
    errors: list[str] = []

    for path in paths:
        frontmatter, body = load_markdown(path)
        rel_path = repo_relative(path)

        if not frontmatter:
            errors.append(f"{rel_path}: отсутствует frontmatter")
            continue

        missing = [field for field in FRONTMATTER_ORDER if field not in frontmatter]
        if missing:
            errors.append(f"{rel_path}: отсутствуют поля {', '.join(missing)}")
            continue

        try:
            heading = find_h1(body)
        except ValueError as error:
            errors.append(f"{rel_path}: {error}")
            continue
        if not heading.startswith(extract_number_from_path(path) + " "):
            errors.append(f"{rel_path}: номер H1 не совпадает с именем файла")
        title = strip_numeric_prefix(heading)
        if frontmatter.get("title") != title:
            errors.append(f"{rel_path}: title не совпадает с H1")

        level = frontmatter.get("level")
        if not isinstance(level, str) or level not in VALID_LEVELS:
            errors.append(f"{rel_path}: некорректный level={level!r}")

        lesson_id = frontmatter.get("id")
        if not isinstance(lesson_id, str) or not lesson_id.strip() or lesson_id != lesson_id.strip():
            errors.append(f"{rel_path}: отсутствует корректный id")
        elif lesson_id in all_ids:
            errors.append(f"{rel_path}: id дублируется с {repo_relative(all_ids[lesson_id])}")
        else:
            all_ids[lesson_id] = path

        domain = frontmatter.get("domain")
        if domain != SECTION_DOMAINS[path.relative_to(REPO_ROOT).parts[0]]:
            errors.append(f"{rel_path}: некорректный domain={domain!r}")

        practice_level = frontmatter.get("practice_level")
        if practice_level != level:
            errors.append(f"{rel_path}: practice_level должен совпадать с level")

        for list_field in FRONTMATTER_LIST_FIELDS:
            field_value = frontmatter.get(list_field)
            if not isinstance(field_value, list):
                errors.append(f"{rel_path}: {list_field} должен быть списком")
                continue
            if any(not isinstance(item, str) or not item.strip() for item in field_value):
                errors.append(f"{rel_path}: {list_field} должен содержать непустые строки")
            if list_field in EDITORIAL_LIST_FIELDS and not field_value:
                errors.append(f"{rel_path}: {list_field} не должен быть пустым")

        prerequisites = frontmatter.get("prerequisites", [])
        if isinstance(lesson_id, str) and isinstance(prerequisites, list):
            graph[lesson_id] = [item for item in prerequisites if isinstance(item, str)]
        if "Сформулируй наблюдаемый результат урока" in str(frontmatter["outcomes"]) or re.search(
            r"^(?:-|\d+\.) (?:\[ \] )?\.\.\.$", body, re.MULTILINE
        ):
            errors.append(f"{rel_path}: незаполненный шаблон")

    for lesson_id, dependencies in graph.items():
        for item in dependencies:
            if item not in all_ids:
                errors.append(f"{lesson_id}: prerequisite {item!r} не найден среди lesson id")
    try:
        list(graphlib.TopologicalSorter(graph).static_order())
    except graphlib.CycleError as error:
        errors.append("Цикл зависимостей: " + " → ".join(error.args[1]))

    if errors:
        print("Ошибки валидации:\n")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Валидация пройдена: {len(paths)} файлов")
    return 0


def prose_lines(body: str, start: int = 1):
    """Строки Markdown вне блоков кода с исходными номерами."""
    fence = ""
    for number, line in enumerate(body.splitlines(), start):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            if not fence:
                fence = marker[1]
            elif marker[1].startswith(fence):
                fence = ""
            continue
        if not fence:
            yield number, line


def check_navigation() -> int:
    lessons = set(list_lesson_paths())
    if not lessons:
        raise ValueError("Не найдено ни одного урока")
    metadata = {path: load_markdown(path)[0] for path in lessons}
    unlinked = {path: set(data["prerequisites"]) for path, data in metadata.items()}
    paths = lessons | {REPO_ROOT / domain / "README.md" for domain in SECTION_DOMAINS
                       if (REPO_ROOT / domain).is_dir()}
    root = REPO_ROOT / "README.md"
    if root.exists():
        paths.add(root)
    by_name = {normalize("NFC", repo_relative(p)): p for p in paths if p.is_file()}
    anchors = {}
    links = []
    errors = []
    for path in sorted(paths):
        if not path.is_file():
            errors.append(f"{repo_relative(path)}: нет индекса")
            continue
        headings = set()
        source = path.read_text(encoding="utf-8-sig")
        head, separator, body = split_markdown(path, source)
        for n, line in prose_lines(body, (head + separator).count("\n") + 1):
            if re.match(r"^#{1,6} ", line):
                text = normalize("NFC", line.split(" ", 1)[1].strip().lower())
                slug = re.sub(r"[^\w -]", "", text).replace(" ", "-")
                candidate = slug
                suffix = 0
                while candidate in headings:
                    suffix += 1
                    candidate = f"{slug}-{suffix}"
                headings.add(candidate)
            for label, url in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", re.sub(r"`[^`]*`", "code", line)):
                if re.match(r"^(?:[a-z]+:|//)", url, re.I):
                    continue
                parts = urlsplit(url)
                file, fragment = unquote(parts.path), unquote(parts.fragment)
                if not file or file.endswith(".md"):
                    links.append((path, n, label, file, fragment))
        anchors[path] = headings

    indexed = set()
    for path, n, label, file, fragment in links:
        where = f"{repo_relative(path)}:{n}"
        target = (path.parent / file).resolve() if file else path
        if not target.is_relative_to(REPO_ROOT):
            errors.append(f"{where}: путь за пределами проекта {file}")
            continue
        target = by_name.get(normalize("NFC", repo_relative(target)))
        if target is None:
            errors.append(f"{where}: нет файла {file}")
            continue
        if fragment and normalize("NFC", fragment) not in anchors[target]:
            errors.append(f"{where}: нет заголовка {file}#{fragment}")
        if target in lessons:
            if path in lessons:
                unlinked[path].discard(metadata[target]["id"])
            if path == REPO_ROOT / target.relative_to(REPO_ROOT).parts[0] / "README.md":
                indexed.add(target)
            number = re.match(r"^(\d+(?:\.\d+)+)(?=\s|$)", label)
            if number and number[1] != extract_number_from_path(target):
                errors.append(f"{where}: подпись {number[1]} ведёт на {target.name}")
    for path, missing in sorted(unlinked.items()):
        if missing:
            errors.append(f"{repo_relative(path)}: нет ссылки на входной урок {', '.join(sorted(missing))}")
    errors.extend(f"{repo_relative(p)}: нет ссылки из README раздела" for p in sorted(lessons - indexed))
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Проверено внутренних ссылок: {len(links)}, уроков в маршрутах: {len(indexed)}")
    return 0


def create_lesson(
    path_arg: str,
    title: str,
    extra_prereqs: list[str],
    extra_skills: list[str],
    extra_outcomes: list[str],
    extra_tags: list[str],
    force: bool,
) -> int:
    path = (REPO_ROOT / path_arg).resolve()
    try:
        relative_path = path.relative_to(REPO_ROOT)
    except ValueError:
        print("Путь должен находиться внутри репозитория", file=sys.stderr)
        return 1

    if path.exists() and not force:
        print(f"Файл уже существует: {repo_relative(path)}", file=sys.stderr)
        return 1

    if relative_path.parts[0] not in SECTION_DOMAINS:
        print("Скрипт поддерживает только доменные разделы репозитория", file=sys.stderr)
        return 1

    if not any(part in LEVEL_BY_FOLDER for part in relative_path.parts[1:-1]):
        print("Новый урок должен лежать внутри папки уровня", file=sys.stderr)
        return 1

    if path.suffix != ".md" or not is_lesson_path(path):
        raise ValueError("Нужен путь к уроку с расширением .md")
    lesson_id = generated_id(path)
    for other, used_id in build_path_index(list_lesson_paths()).items():
        if used_id == lesson_id and other != path_key(path):
            raise ValueError(f"{lesson_id} уже занят в {repo_relative(other)}")
    path.parent.mkdir(parents=True, exist_ok=True)
    number = extract_number_from_path(path)
    domain = SECTION_DOMAINS[relative_path.parts[0]]
    level = normalize_level(None, path)

    metadata = {
        "id": lesson_id,
        "domain": domain,
        "level": level,
        "title": title,
        "prerequisites": extra_prereqs,
        "skills": extra_skills or infer_fallback_skill(title, path),
        "outcomes": extra_outcomes or ["Сформулируй наблюдаемый результат урока"],
        "tags": dedupe([domain, *extra_tags]),
        "practice_level": level,
    }

    body = build_lesson_template(number, title, level)
    write_with_frontmatter(path, metadata, body)
    print(f"Создан файл: {repo_relative(path)}")
    return 0


def build_lesson_template(number: str, title: str, level: str) -> str:
    level_label = LEVEL_LABELS[level]
    return f"""# {number} {title}

## Уровень

{level_label}

## Кратко о теме

Коротко объясни, что это за тема и какую практическую проблему она закрывает.

## Зачем это нужно на практике

- ...
- ...
- ...

## Что уже должно быть знакомо

- ...

## 🎯 Что ты освоишь

- ...
- ...
- ...

## Что важно понять

- ...
- ...
- ...

## Частые ошибки

- ...
- ...

## 🔧 Практика

1. ...
1. ...
1. ...

## ✅ Чеклист

- [ ] ...
- [ ] ...
- [ ] ...

## Как проверить понимание

1. ...
1. ...
1. ...

## Следующий шаг развития

- ...

## 📚 Полезные материалы

- ...
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Управление frontmatter для уроков")
    subparsers = parser.add_subparsers(dest="command", required=True)

    sync_parser = subparsers.add_parser("sync", help="Добавить или обновить frontmatter во всех уроках")
    sync_parser.add_argument("--dry-run", action="store_true", help="Только перечислить изменения")
    sync_parser.add_argument(
        "--rewrite-derived",
        action="store_true",
        help="Обновить только domain, title и practice_level по существующему уровню",
    )

    subparsers.add_parser("check", help="Проверить метаданные, ссылки и маршруты")
    subparsers.add_parser("validate", help="Проверить frontmatter у всех уроков")

    new_parser = subparsers.add_parser("new", help="Создать новый урок с frontmatter и базовым шаблоном")
    new_parser.add_argument("path", help="Путь до нового markdown-файла относительно корня репозитория")
    new_parser.add_argument("--title", required=True, help="Заголовок урока без номера")
    new_parser.add_argument("--prerequisite", action="append", default=[], help="Lesson id для prerequisites")
    new_parser.add_argument("--skill", action="append", default=[], help="Явно задать skill")
    new_parser.add_argument("--outcome", action="append", default=[], help="Явно задать outcome")
    new_parser.add_argument("--tag", action="append", default=[], help="Дополнительный tag")
    new_parser.add_argument("--force", action="store_true", help="Перезаписать существующий файл")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "sync":
        return sync_files(args.rewrite_derived, args.dry_run)

    if args.command == "check":
        return validate_files() or check_navigation()

    if args.command == "validate":
        return validate_files()

    if args.command == "new":
        return create_lesson(
            path_arg=args.path,
            title=args.title,
            extra_prereqs=args.prerequisite,
            extra_skills=args.skill,
            extra_outcomes=args.outcome,
            extra_tags=args.tag,
            force=args.force,
        )

    parser.print_help()
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
