"""Tests for scripts/bump_hadolint.py."""

from __future__ import annotations

import hashlib
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
bump = runpy.run_path(str(ROOT / 'scripts' / 'bump_hadolint.py'))['bump']


def test_bump_moves_every_url_and_hash() -> None:
    seen: list[str] = []

    def fake_hash(url: str) -> str:
        seen.append(url)
        return hashlib.sha256(url.encode()).hexdigest()

    old = (ROOT / 'setup.cfg').read_text()
    new = bump(old, 'v9.9.9', fake_hash)

    assert len(seen) == 5
    assert all(u.startswith('https://github.com/hadolint/hadolint/releases/download/v9.9.9/hadolint-') for u in seen)
    assert seen[-1].endswith('/hadolint-windows-x86_64.exe')
    for url in seen:
        assert f'url = {url}\n' in new
        assert f'sha256 = {hashlib.sha256(url.encode()).hexdigest()}\n' in new
    # Nothing outside the five download blocks changes.
    assert old.count('\n') == new.count('\n')
    assert '[hadolint.exe]' in new and 'marker = sys_platform == "win32"' in new


def test_bump_fails_without_urls() -> None:
    with pytest.raises(SystemExit):
        bump('[metadata]\nname = x\n', 'v9.9.9', lambda url: '0' * 64)
