"""Install the offline phrase pack into Qingjian's macOS data directory."""
from pathlib import Path
from tempfile import NamedTemporaryFile, mkdtemp
import argparse
import re
import shutil


def install(root, extra=None):
    lines = (Path(__file__).with_name("phrases.tsv").read_text(encoding="utf-8").splitlines()
             if extra is None else extra)
    entries = {}
    for line in lines:
        word, pinyin, english = line.split("\t")
        english = english.strip()
        if (not re.fullmatch("[一-龥]+", word) or word in entries
                or not re.fullmatch("[a-z]+( [a-z]+)*", pinyin)
                or len(word) != len(pinyin.split()) or not english or "|" in english
                or not english.isprintable()):
            raise ValueError(word)
        entries[word] = pinyin, english

    dictionary = root / "custom/dicts/qj-bilingual.tsv"
    glossary = root / "learning/user-glossary-en.tsv"
    updates = {}
    for path in (dictionary, glossary):
        if path.is_symlink():
            raise ValueError(f"拒绝覆盖符号链接 {path}")
        old = path.read_bytes() if path.exists() else b""
        keys = {line.split("\t")[0] for line in old.decode("utf-8-sig").splitlines()}
        lines = []
        for word, (pinyin, english) in entries.items():
            if word not in keys:
                value = pinyin + "\t100" if path == dictionary else english
                lines.append(f"{word}\t{value}\n")
        if lines:
            sep = b"\n" if old and not old.endswith(b"\n") else b""
            updates[path] = old, old + sep + "".join(lines).encode()
        print(path.name, "新增", len(lines))
    if not updates:
        return
    backup = Path(mkdtemp(prefix="backup-bilingual-", dir=root))
    print("备份目录", backup)
    for path, (old, new) in updates.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            shutil.copy2(path, backup / path.name)
        with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
            temp.write(new)
        if (path.read_bytes() if path.exists() else b"") != old:
            raise RuntimeError(f"文件正在更新，请重试 {path.name}")
        Path(temp.name).replace(path)


def lookup(root, word):
    path = root / "learning/user-glossary-en.tsv"
    result = None
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            fields = line.split("\t")
            if len(fields) > 1 and fields[0] == word:
                result = fields[1]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="青简双行 · 安装词句包或管理本机译文")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", metavar="中文", help="查本机个人英文释义表")
    group.add_argument("--add", nargs=3, metavar=("中文", "拼音", "英文"),
                       help="仅补充本机词条，不修改项目文件")
    args = parser.parse_args()
    data = Path.home() / "Library/Application Support/Qingjian"
    if not (data / "config.toml").is_file():
        raise SystemExit("请先安装并启用 macOS 版青简")
    if args.check is not None:
        print(lookup(data, args.check) or "个人英文释义表未收录，青简还会查询内置词库。")
    elif args.add:
        install(data, ["\t".join(args.add)])
        print("本机译文：", lookup(data, args.add[0]))
    else:
        install(data)
