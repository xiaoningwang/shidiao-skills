"""Build the four WorkBuddy marketplace ZIPs with Python 3 and PyYAML."""

import argparse
import io
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml


ROOT = Path(__file__).resolve().parents[1]
RULES = "references/sources-and-rules.md"
LINK = re.compile(r"\[([^\]\n]+)\]\((references/[^)\n]+)\)")


def text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} 必须是非空文本")
    return value


def prepare(folder, config):
    name = folder.name
    if not re.fullmatch(r"shidiao-[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"技能目录名称无效 {name}")
    if any(p.is_symlink() for p in (folder, folder / "SKILL.md", folder / "references")):
        raise ValueError(f"{name} 不打包符号链接")
    source = (folder / "SKILL.md").read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", source, re.S)
    if not match:
        raise ValueError(f"{name} 缺少 YAML 头部")
    original = yaml.safe_load(match[1])
    if original["name"] != name:
        raise ValueError(f"{name} 与 SKILL.md 中的 name 不一致")

    meta = config["skills"][name]
    header = {"name": name, "description": text(original["description"], "description")}
    for key in ("display_name", "display_name_en", "description_zh", "description_en"):
        header[key] = text(meta[key], f"{name}.{key}")
    for key in ("examples_zh", "examples_en"):
        if not isinstance(meta[key], list) or not meta[key]:
            raise ValueError(f"{name}.{key} 需要示例列表")
        header[key] = [text(item, f"{name}.{key}") for item in meta[key]]
    if len(header["examples_zh"]) != len(header["examples_en"]):
        raise ValueError(f"{name} 中英文示例数量不一致")
    for key in ("version", "author"):
        header[key] = text(config[key], key)

    # Only explicitly referenced Markdown files enter a public package.
    files = {}

    def convert(link):
        label, ref = link.groups()
        if not re.fullmatch(r"references/[\w-]+\.md", ref):
            raise ValueError(f"{name} 引用路径无效 {ref}")
        path = folder / ref
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"{name} 引用不可用 {ref}")
        files[ref] = path.read_bytes()
        return f"{label} @{ref}"

    body = LINK.sub(convert, match[2])
    if RULES not in files:
        raise ValueError(f"{name} 缺少 {RULES} 引用")
    front = yaml.safe_dump(header, allow_unicode=True, sort_keys=False, width=1000)
    files["SKILL.md"] = f"---\n{front}---\n{body}".encode("utf-8")
    return files


def archive(name, files):
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as package:
        for path, data in sorted(files.items()):
            entry = ZipInfo(f"{name}/{path}", date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(buffer) as check:
        for path, data in files.items():
            if check.read(f"{name}/{path}") != data:
                raise ValueError(f"{name}/{path} 解压校验失败")
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    config = json.loads((ROOT / "workbuddy.json").read_text(encoding="utf-8"))
    folders = sorted(p for p in (ROOT / "skills").glob("shidiao-*") if p.is_dir())
    if len(folders) != 4 or {p.name for p in folders} != set(config["skills"]):
        raise ValueError("workbuddy.json 必须与四个技能目录逐一对应")
    skills = {p.name: prepare(p, config) for p in folders}
    if len({files[RULES] for files in skills.values()}) != 1:
        raise ValueError("四份来源与规则文件内容不一致")
    args.out.mkdir(parents=True, exist_ok=True)
    for name, files in skills.items():
        target = args.out / f"{name}.zip"
        if target.is_symlink():
            raise ValueError(f"拒绝覆盖符号链接 {target}")
        target.write_bytes(archive(name, files))
        print(target)


if __name__ == "__main__":
    main()
