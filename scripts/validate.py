# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown-it-py==4.0.0", "pyyaml==6.0.3"]
# ///
"""Check the public skill bundles without installing or executing them."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MARKDOWN = MarkdownIt().enable("table")
PRIVACY_CHECKS = {
    "local path": re.compile(
        r"(?i)(?:\b[a-z]:[\\/]|/(?:home|Users)/|file://|~/|%USERPROFILE%|[$]HOME[\\/])"
    ),
    "email address": re.compile(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}"),
    "possible credential": re.compile(
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:gh[pousr]_|github_pat_|sk-)[\w-]{20,}"
    ),
}


def check_links(path: Path, body: str, boundary: Path) -> None:
    # The Markdown parser skips fenced examples and inline code.
    for block in MARKDOWN.parse(body):
        for token in block.children or []:
            if token.type not in ("link_open", "image"):
                continue
            attribute = "href" if token.type == "link_open" else "src"
            url = urlsplit(token.attrs[attribute])
            if url.scheme == "https" and url.netloc:
                continue
            if not url.path and not url.scheme and not url.netloc and url.fragment:
                continue
            target = (path.parent / unquote(url.path)).resolve()
            if (
                url.scheme
                or url.netloc
                or not target.is_relative_to(boundary)
                or not target.is_file()
            ):
                raise SystemExit(
                    f"{path.relative_to(ROOT)} has a missing or out-of-bundle link"
                )


def check_skill_file(path: Path, bundle: Path) -> None:
    label = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    for reason, pattern in PRIVACY_CHECKS.items():
        match = pattern.search(text)
        if match:
            line = text.count("\n", 0, match.start()) + 1
            raise SystemExit(
                f"{label}:{line} contains a {reason}. Review before publishing."
            )

    fields = {}
    body = text
    if text.startswith("---\n"):
        header, end, body = text[4:].partition("\n---\n")
        try:
            fields = yaml.safe_load(header)
        except yaml.YAMLError as error:
            raise SystemExit(f"{label} has invalid YAML") from error
        if not end or not isinstance(fields, dict):
            raise SystemExit(f"{label} needs valid frontmatter")

    if path.name == "SKILL.md":
        name = bundle.name
        if (
            fields.get("name") != name
            or len(name) > 64
            or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)
        ):
            raise SystemExit(f"{label} needs a valid skill name matching its directory")
        description = fields.get("description")
        if (
            not isinstance(description, str)
            or not 1 <= len(description.strip()) <= 1024
            or not body.strip()
        ):
            raise SystemExit(f"{label} needs a description and instructions")

    check_links(path, body, bundle)


def main() -> None:
    if not SKILLS.is_dir() or not any(SKILLS.iterdir()):
        raise SystemExit("No skill directories found.")
    if SKILLS.is_symlink() or any(p.is_symlink() for p in SKILLS.rglob("*")):
        raise SystemExit("Use regular files so every skill works as a standalone copy.")
    for bundle in sorted(SKILLS.iterdir()):
        if not (bundle / "SKILL.md").is_file():
            raise SystemExit(f"Expected skills/{bundle.name}/SKILL.md")
        files = sorted(bundle.rglob("*.md"))
        for path in files:
            check_skill_file(path, bundle)
        print(f"Checked {bundle.name} ({len(files)} Markdown files)")

    agent_docs = sorted((ROOT / "docs" / "agent").glob("*.md"))
    for path in (ROOT / "README.md", ROOT / "AGENTS.md", *agent_docs):
        check_links(path, path.read_text(encoding="utf-8"), ROOT)


if __name__ == "__main__":
    main()
