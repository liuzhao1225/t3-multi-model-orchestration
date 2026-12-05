# Maintainer Contract (`t3-multi-model-orchestration`)

This file governs repository maintenance and releases for the `t3-multi-model-orchestration` skill. It is committed to Git so any maintainer or agent working in this repository on any machine follows the same contract.

## 1. Version & Identity Single Source of Truth

- `SKILL.md` frontmatter `name` (`t3-multi-model-orchestration`) must match the LimHub `--skill` slug (`t3-multi-model-orchestration`); LimHub rejects publishes when they differ.
- `SKILL.md` frontmatter `version` (SemVer `x.y.z`) is the **only** version field in this repository.
- Keep `version:` near the top of `SKILL.md` (within the first 2,048 bytes), because `scripts/check_update.py` fetches remote versions via `raw.githubusercontent.com` with `Range: bytes=0-2047`.
- Any released change to `SKILL.md`, `references/`, or `scripts/` **must** increment `version` in `SKILL.md` before publishing.
- Maintainer-only changes that do not alter shipped skill files (such as updating `AGENTS.md`) do not require a version bump.

## 2. Repository & Script Invariants

- **No private/internal identifiers**: never commit internal registry domains, private namespaces, account IDs, or tokens anywhere in this repository. Third-party registry metadata (such as `.lim-install.json`) is discovered dynamically at runtime only.
- **Update checker safety**: keep `scripts/check_update.py` Python 3 standard-library only (zero third-party dependencies), read-only and non-blocking by default, and gated behind `--apply` (only after explicit user confirmation) for any file mutation.

## 3. Release Workflow (GitHub & LimHub)

Keep `SKILL.md` `version`, GitHub tag `v<version>`, and registry version strictly aligned.

### Pre-flight verification

```bash
python3 scripts/check_update.py --force --json
```

Confirm `current` matches the new `version` in `SKILL.md` and there are no syntax or parsing errors.

### Step 1: Push & tag on GitHub

```bash
git commit -am "release: v<version>"
git tag -a v<version> -m "v<version>"
git push origin main v<version>
```

### Step 2: Publish to LimHub (if `lim` CLI is available and logged in)

Package **only** the consumer-facing allowlist (`SKILL.md`, `README.md`, `references/`, `scripts/`) into a clean temporary directory. Exclude `.git`, `.gitignore`, `LICENSE`, `AGENTS.md`, `__pycache__`, and `.DS_Store` (top-level dotfiles such as `.gitignore` are rejected by registry validation, and maintainer docs should not be bundled for skill consumers). Omit `--namespace` so `lim` uses the active authenticated account.

```bash
TMP=$(mktemp -d)
cp SKILL.md README.md "$TMP/"
cp -R references scripts "$TMP/"
find "$TMP" -name '__pycache__' -exec rm -rf {} + -o -name '.DS_Store' -delete
lim publish --file "$TMP" --skill t3-multi-model-orchestration --version <version> --changelog "<concise release summary>" --wait
rm -rf "$TMP"
```

### Step 3: Post-release check

- GitHub `raw.githubusercontent.com` may serve cached content for up to ~5 minutes after pushing `main`; verify remote version detection once the CDN refreshes.
- If a registry publish fails due to packaging/validation issues and consumes that version number on the server, fix the issue, bump to the next patch version in `SKILL.md`, and re-release both GitHub and LimHub so version numbers remain identical across channels.
