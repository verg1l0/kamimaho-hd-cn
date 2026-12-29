"""只用虚构文件运行。无需游戏、补丁或网络。"""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check


def sha(data):
    return hashlib.sha256(data).hexdigest()


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())) / "游戏 目录"
        self.arc = self.root / "arc"
        self.arc.mkdir(parents=True)
        self.overlay = self.arc / "patch2.xp3"
        base = {"data.xp3": b"base", "arc/patch.xp3": b"dlc"}
        for name, content in base.items():
            (self.root / name).write_bytes(content)
        self.enterContext(patch.multiple(
            check, BASE={name: sha(data) for name, data in base.items()},
            PATCH_SHA=sha(b"new"), LEGACY_SHA=sha(b"old")
        ))

    def invoke(self, *args, code=1, path=None):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            result = check.main([*args, str(path or self.root)])
        self.assertEqual(result, code, out.getvalue() + err.getvalue())
        self.assertEqual((out if code else err).getvalue(), "")
        message = (err if code else out).getvalue()
        self.assertNotIn(str(self.root), message)
        return message

    def test_install_and_remove(self):
        self.invoke("--before", code=0)
        self.assertIn("尚未找到", self.invoke())
        self.overlay.write_bytes(b"new")
        self.assertIn(check.VERSION, self.invoke(code=0))
        self.assertIn("无须重复", self.invoke("--before"))
        self.overlay.unlink()
        self.invoke("--before", code=0)

    def test_keep_old_and_unknown_files(self):
        for content, message in [(b"old", "v1.0.0"), (b"other", "不要覆盖")]:
            self.overlay.write_bytes(content)
            for args in ([], ["--before"]):
                self.assertIn(message, self.invoke(*args))
                self.assertEqual(self.overlay.read_bytes(), content)

    def test_game_or_dlc_mismatch_even_if_patch_is_correct(self):
        self.overlay.write_bytes(b"new")
        for file in check.BASE:
            original = (self.root / file).read_bytes()
            (self.root / file).write_bytes(b"changed")
            self.assertIn(file, self.invoke())
            (self.root / file).unlink()
            self.assertIn(file, self.invoke("--before"))
            (self.root / file).write_bytes(original)

    def test_nested_and_misplaced(self):
        (self.arc / "arc").mkdir()
        nested = self.arc / "arc" / self.overlay.name
        nested.write_bytes(b"new")
        self.assertIn("多套", self.invoke())
        nested.rename(self.root / self.overlay.name)
        self.assertIn("根目录有", self.invoke("--before"))

    def test_other_patch_even_if_patch2_matches(self):
        self.overlay.write_bytes(b"new")
        (self.arc / "PATCH10.XP3").write_bytes(b"other")
        self.assertIn("其他编号", self.invoke())

    def test_link_is_not_an_installed_file(self):
        try:
            self.overlay.symlink_to(self.root / "missing")
        except OSError:
            self.skipTest("系统不允许创建符号链接")
        self.assertIn("链接", self.invoke("--before"))

    def test_unreadable_file_is_not_absent(self):
        with patch.object(check, "sha256", side_effect=PermissionError):
            self.assertIn("无法读取", self.invoke("--before", code=2))

    def test_zip_identifies_both_packages_by_content(self):
        archive = self.root / "重新命名的下载 (1).zip"
        # 只替换摘要，实际配置中漏掉任一渠道时测试仍应失败。
        packages = {sha(label.encode()): label for label in check.ZIP_BY_SHA256.values()}
        with patch.object(check, "ZIP_BY_SHA256", packages):
            for label in ("GitHub 原包", "鲲站托管包"):
                with self.subTest(label=label):
                    content = label.encode()
                    archive.write_bytes(content)
                    output = self.invoke("--zip", path=archive, code=0)
                    self.assertIn(label, output)
                    self.assertIn(check.VERSION, output)
                    archive.write_bytes(content + b"!")
                    self.assertIn("不符", self.invoke("--zip", path=archive))

    def test_zip_missing_or_misleading_name(self):
        archive = self.root / "Kamimaho-HD-CN-1.0.1-XP3.zip"
        self.assertIn("找不到 ZIP", self.invoke("--zip", path=archive))
        archive.write_bytes(b"not a release")
        self.assertIn("不符", self.invoke("--zip", path=archive))


if __name__ == "__main__":
    unittest.main()
