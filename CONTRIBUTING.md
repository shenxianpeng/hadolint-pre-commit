# Contributing

## Cutting a release

The package version is derived entirely from the GitHub release tag — the PyPI
version is exactly the tag you enter on the release form (with the leading `v`
stripped). There are **no manual version bumps** and **no command-line steps**.

1. Open [GitHub Releases](https://github.com/shenxianpeng/hadolint-pre-commit/releases)
   and edit the draft that the [release-drafter workflow](.github/workflows/release-drafter.yml)
   keeps up to date. Its tag is already the next version,
   `<hadolint-version>.<wrapper-patch>`: e.g. `v2.15.1.2` is hadolint `2.15.1`
   + 2nd wrapper bug fix, and the wrapper patch resets to `0` when a new
   hadolint version is bundled.
2. Click **Publish release** — the
   [publish workflow](.github/workflows/publish.yml) builds all platform
   wheels and publishes them to PyPI under that exact version.

Tag `vX.Y.Z.W` → PyPI version `X.Y.Z.W`.

## Updating the bundled hadolint version

The [Bump hadolint workflow](.github/workflows/bump-hadolint.yml) checks for a
new [hadolint release](https://github.com/hadolint/hadolint/releases) every day
and opens a PR that does steps 1–4 below (run it from the Actions tab to check
right away). To do it by hand:

1. Download the five binaries: `hadolint-linux-x86_64`, `hadolint-linux-arm64`,
   `hadolint-macos-x86_64`, `hadolint-macos-arm64`, `hadolint-windows-x86_64.exe`
2. Compute the `sha256` hash of each binary (e.g. `shasum -a 256 <file>`)
3. Update the URLs and hashes in `setup.cfg`
4. Update the `rev:` examples in `README.md` to `v<hadolint-version>.0`
5. Open a PR; once merged, cut a release as described above
