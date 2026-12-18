"""Check that the three plugin manifests discover the same skills. Python 3.9+."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def check_references(mode):
    """Follow inline Markdown links from the skill entry, without fetching URLs."""
    pending = [mode / "SKILL.md"]
    seen = set()
    while pending:
        doc = pending.pop()
        if doc in seen:
            continue
        seen.add(doc)
        text = doc.read_text(encoding="utf-8")
        if not text.strip():
            raise ValueError(f"空文档 {doc.name}")
        text = re.sub(r"```.*?```|~~~.*?~~~|`[^`\n]*`", "", text, flags=re.S)
        for href in re.findall(r"\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)", text):
            url = urlsplit(href.strip("<>"))
            if url.scheme in ("http", "https", "mailto") or url.netloc and not url.scheme:
                continue
            relative = Path(unquote(url.path))
            if url.scheme or relative.is_absolute():
                raise ValueError(f"{doc.name} 请用相对路径引用 {href}")
            if not url.path:
                continue
            target = (doc.parent / relative).resolve()
            if not target.is_relative_to(mode) or not target.is_file():
                raise ValueError(f"{doc.name} 引用越界或文件不存在 {href}")
            if target.suffix.lower() == ".md":
                pending.append(target)
    for name in ("mode.md", "delegation.md", "worker.md"):
        if (mode / "references" / name) not in seen:
            raise ValueError(f"从 SKILL.md 无法到达 references/{name}")


def check():
    versions = set()
    for client in ("codex", "cursor", "antigravity"):
        manifest = read(f".{client}-plugin/plugin.json")
        if manifest["name"] != "lry-agent" or not manifest["version"]:
            raise ValueError(f"{client} 的插件名或版本不正确")
        versions.add(manifest["version"])
        if client != "antigravity" and manifest["skills"] != "./skills/":
            raise ValueError(f"{client} 应指向 ./skills/")
        if client == "antigravity" and "skills" in manifest:
            raise ValueError("Antigravity 默认读取 skills/，请勿重复声明")
    if len(versions) != 1:
        raise ValueError("三个插件版本需要同步")
    for path in (".agents/plugins/marketplace.json", ".cursor-plugin/marketplace.json"):
        catalog = read(path)
        plugin, = catalog["plugins"]
        source = plugin["source"]
        expected = {"source": "local", "path": "./"} if path.startswith(".agents") else "./"
        if catalog["name"] != "lry-plugins" or plugin["name"] != "lry-agent" or source != expected:
            raise ValueError(f"插件索引错误 {path}")

    names = []
    for skill in sorted((ROOT / "skills").iterdir()):
        if not skill.is_dir() or skill.name.startswith("."):
            continue
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", skill.name) or len(skill.name) > 64:
            raise ValueError(f"技能目录名不合规 {skill.name}")
        contents = (skill / "SKILL.md").read_text(encoding="utf-8")
        start, header, body = contents.split("---\n", 2)
        if start or f"name: {skill.name}" not in header.splitlines() or not body.strip():
            raise ValueError(f"检查 {skill.name} 的名称和正文")
        if not re.search(r"^description: +\S", header, re.M):
            raise ValueError(f"缺少技能描述 {skill.name}")
        names.append(skill.name)
    if names != ["lry-mode"]:
        raise ValueError("只允许注册 lry-mode，其他流程请放到该入口的 references/ 下")
    mode = ROOT / "skills/lry-mode"
    meta = (mode / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[1]
    if meta.splitlines().count("disable-model-invocation: true") != 1:
        raise ValueError("Cursor 与 Antigravity 需要显式激活设置")
    ui = (mode / "agents/openai.yaml").read_text(encoding="utf-8")
    if "policy:\n  allow_implicit_invocation: false" not in ui:
        raise ValueError("Codex 禁止隐式调用的配置缺失")
    check_references(mode)
    for item in ("AGENTS.md", "GEMINI.md", ".cursor/rules", "rules", "hooks", "hooks.json", "mcp.json", "mcp_config.json"):
        if (ROOT / item).exists():
            raise ValueError(f"发现可能绕过显式入口的配置 {item}")
    print(f"lry-agent {versions.pop()} · Codex / Cursor / Antigravity · {', '.join(names)}")


if __name__ == "__main__":
    try:
        check()
    except (ValueError, KeyError, OSError, TypeError) as error:
        sys.exit(f"检查失败 {error}")
