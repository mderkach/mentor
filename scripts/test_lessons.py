"""Проверки CLI в изолированной копии, без записи в рабочее дерево."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("lesson_frontmatter.py")
LESSON = """---
id: "html-1.1"
domain: "html"
level: "senior-plus"
title: "Формы"
prerequisites: []
skills:
  - "forms"
outcomes:
  - "Проверить форму"
tags:
  - "html"
practice_level: "senior-plus"
---

# 1.1 Формы

## Что уже должно быть знакомо

[1.0 Вводная](./1.0-start.md)
"""


class Lessons(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "scripts").mkdir()
        shutil.copy(SCRIPT, self.root / "scripts")
        self.path = self.root / "01-html/40-senior/1.1-forms.md"
        self.path.parent.mkdir(parents=True)
        self.path.write_text(LESSON)
        self.first = self.path.with_name("1.0-start.md")
        self.first.write_text(LESSON.split("##")[0].replace("1.1", "1.0").replace("Формы", "Вводная"))
        self.index = self.path.parents[1] / "README.md"
        self.index.write_text("[1.0 Вводная](40-senior/1.0-start.md)\n[1.1 Формы](40-senior/1.1-forms.md)\n")

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "scripts/" + SCRIPT.name, *args], cwd=self.root,
                                capture_output=True, text=True)
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(result.returncode, 0 if ok else 1, output)
        return output

    def test_preserve_editorial_values(self):
        source = LESSON.replace('tags:', 'source: "Автор"\ntags:')
        self.path.write_text(source)
        for args in [(), ("--rewrite-derived",)]:
            self.cli("sync", *args)
            self.assertEqual(self.path.read_text(), source)

    def test_update_title_only(self):
        self.path.write_text(LESSON.replace("# 1.1 Формы", "# 1.1 Форма"))
        self.cli("sync", "--rewrite-derived")
        self.assertEqual(self.path.read_text(), LESSON.replace('Формы', 'Форма'))

    def test_preserve_bom_and_line_endings(self):
        for prefix, ending in [("", "\n"), ("\ufeff", "\r\n"), ("\ufeff", "\n")]:
            with self.subTest(prefix=prefix, ending=ending):
                source = prefix + LESSON.replace("\n", ending) + "\r\n"
                self.path.write_bytes(source.replace("# 1.1 Формы", "# 1.1 Форма").encode())
                self.cli("sync", "--rewrite-derived", "--dry-run")
                self.assertEqual(self.path.read_bytes(), source.replace("# 1.1 Формы", "# 1.1 Форма").encode())
                self.cli("sync", "--rewrite-derived")
                self.assertEqual(self.path.read_bytes(), source.replace("Формы", "Форма").encode())
                self.cli("check")

    def test_mixed_header_separators(self):
        source = LESSON.replace("\n---\n", "\r\n---\r\n", 1)
        self.path.write_bytes(source.replace("# 1.1 Формы", "# 1.1 Форма").encode())
        self.cli("sync", "--rewrite-derived")
        self.assertEqual(self.path.read_bytes(), source.replace("Формы", "Форма").encode())

    def test_reject_symlink_before_write(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "author.md"
            source = LESSON.replace("# 1.1 Формы", "# 1.1 Форма")
            target.write_text(source)
            self.path.unlink()
            self.path.symlink_to(target)
            self.cli("sync", "--rewrite-derived", ok=False)
            self.assertEqual(target.read_text(), source)

    def test_prerequisite_id_without_number(self):
        self.first.write_text(self.first.read_text().replace("html-1.0", "intro"))
        self.cli("sync", "--rewrite-derived")
        self.assertEqual(self.path.read_text(), LESSON)
        self.path.write_text(LESSON.replace("prerequisites: []\n", ""))
        self.cli("sync")
        self.assertIn('  - "intro"', self.path.read_text())

    def test_reject_blank_id_and_fenced_heading(self):
        self.path.write_text(LESSON.replace('"html-1.1"', '"  "'))
        self.cli("validate", ok=False)
        self.path.write_text(LESSON.replace("# 1.1 Формы", "~~~md\n# 1.1 Формы\n~~~"))
        self.cli("validate", ok=False)

    def test_links_with_query_and_unicode(self):
        self.path.write_text(LESSON + "[тут](missing.md?plain=1)")
        self.cli("check", ok=False)
        self.first.rename(self.first.with_name("1.0-й.md"))
        self.index.write_text(self.index.read_text().replace("1.0-start.md", "1.0-й.md"))
        self.path.write_text(LESSON.replace("1.0-start.md", "1.0-и\u0306.md?plain=1#10-вводная"))
        self.cli("check")
        self.path.write_text(self.path.read_text().replace("prerequisites: []\n", ""))
        sibling = self.first.with_name("1.0.1-extra.md")
        sibling.write_text(self.first.with_name("1.0-й.md").read_text().replace("1.0", "1.0.1"))
        self.cli("sync")
        self.assertIn('  - "html-1.0"', self.path.read_text())
        sibling.unlink()
        self.path.write_text(self.path.read_text().replace("#10-вводная", "#absent"))
        self.cli("check", ok=False)

    def test_missing_is_not_empty(self):
        self.path.write_text(LESSON.replace("prerequisites: []\n", ""))
        self.cli("sync")
        self.assertIn('  - "html-1.0"', self.path.read_text())
        self.cli("validate")

    def test_reject_corrupt_metadata_without_partial_write(self):
        original = self.first.read_text().replace('tags:\n  - "html"\n', '')
        self.first.write_text(original)
        for invalid in ['id: "x"', '  broken: true', 'title: "bad\\q"', 'tags: [oops']:
            source = LESSON.replace('domain:', invalid + '\ndomain:')
            self.path.write_text(source)
            self.cli("sync", ok=False)
            self.assertEqual(self.first.read_text(), original)
            self.assertEqual(self.path.read_text(), source)

    def test_domain_cycle_and_empty_scaffold(self):
        for old, new in [('domain: "html"', 'domain: "css"'), ('prerequisites: []', 'prerequisites:\n  - "html-1.1"'),
                         ('Проверить форму', 'Сформулируй наблюдаемый результат урока'), ('# 1.1 Формы', '')]:
            self.path.write_text(LESSON.replace(old, new))
            self.cli("validate", ok=False)

    def test_cycle(self):
        self.first.write_text(self.first.read_text().replace('prerequisites: []','prerequisites:\n  - "html-1.1"'))
        self.path.write_text(LESSON.replace('prerequisites: []','prerequisites:\n  - "html-1.0"'))
        self.cli("validate", ok=False)

    def test_new(self):
        self.cli("new", "01-html/10-intern/1.1-other.md", "--title", "Дубль", ok=False)
        p = "06-ui-frameworks/10-intern/vue/6.1-example.md"
        self.cli("new", p, "--title", "Пример")
        self.assertIn('id: "ui-vue-6.1"', (self.root / p).read_text())
        self.cli("validate", ok=False)

    def test_prerequisite_needs_a_visible_link(self):
        source = LESSON.replace("prerequisites: []", 'prerequisites:\n  - "html-1.0"')
        self.path.write_text(source.replace("[1.0 Вводная](./1.0-start.md)", "Смотри вводную"))
        self.cli("validate")
        self.assertIn("html-1.0", self.cli("check", ok=False))
        self.path.write_text(source)
        self.cli("check")

    def test_check_rejects_empty_corpus(self):
        shutil.rmtree(self.root / "01-html")
        self.cli("check", ok=False)

    def test_navigation(self):
        self.cli("check")
        for target in ["[1.5 Ошибка](./1.0-start.md)", "[1.0 Вводная](./missing.md)", "[тут](#missing)"]:
            self.path.write_text(LESSON + target)
            self.cli("check", ok=False)
        self.path.write_text(LESSON + "\n```md\n[x](missing.md)\n```\n\n`[x](missing.md)`\n")
        self.cli("check")
        self.index.write_text("")
        self.cli("check", ok=False)


if __name__ == "__main__":
    unittest.main()
