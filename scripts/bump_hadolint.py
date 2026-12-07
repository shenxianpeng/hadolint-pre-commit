"""Point setup.cfg at a hadolint release and refresh every binary's sha256.

Usage: python scripts/bump_hadolint.py v2.16.1

Each binary is downloaded and hashed here rather than read from upstream's
checksum files, whose layout has changed between releases. A missing asset
fails the run, so a renamed binary never ships with a stale hash.
"""

from __future__ import annotations

import hashlib
import re
import sys
import urllib.request
from pathlib import Path
from typing import Callable

SETUP_CFG = Path(__file__).resolve().parent.parent / 'setup.cfg'
URL_RE = re.compile(
    r'(?P<key>url = )(?P<base>https://github\.com/hadolint/hadolint/releases/download/)[^/\s]+(?P<file>/\S+)'
    r'(?P<sha>\n\s*sha256 = )[0-9a-f]{64}'
)


def sha256_of(url: str) -> str:
    with urllib.request.urlopen(url, timeout=120) as resp:
        return hashlib.sha256(resp.read()).hexdigest()


def bump(text: str, tag: str, hash_url: Callable[[str], str] = sha256_of) -> str:
    """Return ``text`` with every hadolint download URL moved to ``tag``."""

    def repl(m: re.Match[str]) -> str:
        url = m['base'] + tag + m['file']
        return m['key'] + url + m['sha'] + hash_url(url)

    new, count = URL_RE.subn(repl, text)
    if count == 0:
        raise SystemExit('no hadolint download URLs found in setup.cfg')
    return new


def main(argv: list[str]) -> None:
    (tag,) = argv
    if not re.fullmatch(r'v\d+\.\d+\.\d+', tag):
        raise SystemExit(f'unexpected hadolint tag: {tag!r}')
    SETUP_CFG.write_text(bump(SETUP_CFG.read_text(), tag))


if __name__ == '__main__':
    main(sys.argv[1:])
