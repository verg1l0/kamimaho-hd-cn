"""只读检查《纸上的魔法使》Steam 高清版精校补丁。Python 3.11+，仅需标准库。"""
import argparse
import hashlib
from pathlib import Path
import re
import stat
import sys

VERSION = "v1.0.1"
# 鲲站重新打包后整包摘要会变。核对原包与托管包的全部文件后再更新。
ZIP_BY_SHA256 = {
    "479d0cf09dfd0493d74d9e5c5b22095cef0974f0b092e216b5d60e937c4ea6f0": "GitHub 原包",
    "381d03e07733fcb1636b14362eeb47b95ddabda24e87d58eaaa692687f65a683": "鲲站托管包",
}
BASE = {
    "data.xp3": "3e1b7a37c1994bf66c91db3d7b29a21eeaba71f587b0e7c290810400e2d03845",
    "arc/patch.xp3": "57ce492f4e58e3ace636ab25243456e89b7fdbac0f15a1e4125869edf30d2ffa",
}
PATCH = "arc/patch2.xp3"
PATCH_SHA = "65e2b5733cb2fd6965c363c10e7191f49da44a5f86a8bc82beb9b7001ff2d3b8"
LEGACY_SHA = "63cce9b91f6c11b3a0add42fc6f67a4906743299c8e8e025f3625cb8276b05da"


class CheckError(Exception):
    """可直接显示给用户的提示，不含本机绝对路径。"""


def inspect_path(path, label, *, directory=False, optional=False):
    try:
        info = path.lstat()
    except FileNotFoundError:
        if optional:
            return False
        if label == "下载的 ZIP":
            raise CheckError("找不到 ZIP，请检查下载路径和文件名。") from None
        raise CheckError(f"找不到{label}。请核对游戏根目录、游戏和 DLC 是否完整。") from None
    # Windows 目录联接也可能把检查引向另一套安装文件。
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise CheckError(f"{label} 是链接或重解析点，请改用实际目录和文件。")
    correct_type = stat.S_ISDIR if directory else stat.S_ISREG
    if not correct_type(info.st_mode):
        raise CheckError(f"{label} 类型异常，请检查是否选错文件或目录。")
    return True


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_zip(path):
    inspect_path(path, "下载的 ZIP")
    package = ZIP_BY_SHA256.get(sha256(path))
    if package is None:
        raise CheckError(f"ZIP 与 {VERSION} 的两个发行包均不符。请从项目首页重新下载补丁，勿使用源代码压缩包。")
    return f"ZIP 校验通过（{VERSION}，{package}）。"


def check_game(root, before):
    inspect_path(root, "游戏根目录", directory=True)
    inspect_path(root / "arc", "arc 文件夹", directory=True)
    for name, expected in BASE.items():
        inspect_path(root / name, name)
        if sha256(root / name) != expected:
            raise CheckError(f"{name} 与适配版本不符。先检查游戏和 DLC 版本，请勿覆盖。")

    for folder in (root, root / "arc"):
        for entry in folder.iterdir():
            if not re.fullmatch(r"patch[0-9]+\.xp3", entry.name, re.IGNORECASE):
                continue
            if folder == root:
                raise CheckError("游戏根目录有编号补丁。请确认来源，本补丁应放在 arc 里面。")
            if entry != root / PATCH:
                raise CheckError("arc 中还有其他编号补丁。请先确认兼容性，保留现有文件。")

    nested = root / "arc" / "arc"
    if inspect_path(nested, "arc/arc", optional=True, directory=True):
        if inspect_path(nested / "patch2.xp3", "arc/arc/patch2.xp3", optional=True):
            raise CheckError("多套了一层 arc。请确认文件来源，正确位置是 arc/patch2.xp3。")

    if not inspect_path(root / PATCH, PATCH, optional=True):
        if before:
            return "原件匹配，未发现编号补丁。确认没有其他剧本补丁后可安装。"
        raise CheckError(f"尚未找到 {PATCH}，请按安装说明复制补丁。")
    actual = sha256(root / PATCH)
    if actual == LEGACY_SHA:
        raise CheckError("发现 v1.0.0。请先用对应旧安装器卸载，手动安装的旧版请移出备份。")
    if actual != PATCH_SHA:
        raise CheckError(f"{PATCH} 来源未知或内容不同。请保留，不要覆盖或删除。")
    if before:
        raise CheckError(f"已检测到 {VERSION}，无须重复安装。")
    return f"原件及 {VERSION} 补丁匹配。启动后请再看标题菜单右下角的版本标识。"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="游戏根目录，或配合 --zip 指定发行 ZIP 路径")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--before", action="store_true", help="检查首次安装条件")
    group.add_argument("--zip", action="store_true", help="核对完整 ZIP，自动识别 GitHub 原包和鲲站托管包")
    args = parser.parse_args(argv)
    try:
        print(check_zip(args.path) if args.zip else check_game(args.path, args.before))
    except CheckError as exc:
        print(exc, file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"无法读取文件（{type(exc).__name__}）。请检查路径、权限或文件占用。", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
