from pathlib import Path
from runpy import run_path
import unittest

mask_paths = run_path(str(Path(__file__).resolve().parents[1] / "LogMask.pyw"))["mask_paths"]


class LogMaskTests(unittest.TestCase):
    def test_replaces_names_in_windows_paths_with_spaces_and_unicode(self):
        original = r'Ошибка "C:\Users\Имя Фамилия\report.txt" возле d:\USERS\dev\x'
        expected = r'Ошибка "C:\Users\<user>\report.txt" возле d:\USERS\<user>\x'
        self.assertEqual(mask_paths(original), (expected, 2))

    def test_unix_and_forward_slash_windows_paths(self):
        self.assertEqual(
            mask_paths("/home/local/a /Users/local/b C:/Users/local/c"),
            ("/home/<user>/a /Users/<user>/b C:/Users/<user>/c", 3),
        )

    def test_does_not_touch_unrelated_text_and_is_idempotent(self):
        text = "https://home/example/report\nusers=3\nC:/Users/<user>/x"
        self.assertEqual(mask_paths(text), (text, 0))
