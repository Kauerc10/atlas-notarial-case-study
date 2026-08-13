from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_FILES = tuple(ROOT.rglob("*.md"))
LINK_PATTERN = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)#]+)(?:#[^)]*)?\)")
FORBIDDEN_PATTERNS = {
    "tenant identifier": re.compile(r"\bcartorio-[a-z0-9]+(?:-[a-z0-9]+)+\b", re.IGNORECASE),
    "Firebase endpoint": re.compile(r"firebaseio\.com", re.IGNORECASE),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_-]{10,}"),
    "GitHub token": re.compile(r"gh[pousr]_[0-9A-Za-z_]{20,}", re.IGNORECASE),
    "private key marker": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "operational email": re.compile(r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}


def relative_path(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def validate_document(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")

    if not re.search(r"^#\s+\S", text, re.MULTILINE):
        errors.append(f"{relative_path(path)}: missing level-one title")

    for label, pattern in FORBIDDEN_PATTERNS.items():
        if pattern.search(text):
            errors.append(f"{relative_path(path)}: contains forbidden {label}")

    for match in LINK_PATTERN.finditer(text):
        target = (path.parent / match.group(1)).resolve()
        if not target.is_file():
            errors.append(
                f"{relative_path(path)}: broken local link '{match.group(1)}'"
            )

    return errors


def main() -> int:
    errors = [error for path in MARKDOWN_FILES for error in validate_document(path)]
    if errors:
        print("Documentation validation failed:", *errors, sep="\n- ")
        return 1

    print(f"Documentation validation passed for {len(MARKDOWN_FILES)} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
