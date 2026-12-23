# Contributing to Loru

Thanks for contributing to Loru. This guide covers local setup, tests, the good-first-issue path, PR expectations, and the MergeOS bounty claim flow.

## Local setup

Loru requires **Python 3.11+**.

### macOS / Linux

```bash
git clone https://github.com/mergeos-bounties/Loru.git
cd Loru
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
```

### Windows (PowerShell)

```powershell
git clone https://github.com/mergeos-bounties/Loru.git
cd Loru
python -m venv .venv
.\.venv\Scripts\activate
pip install -U pip
pip install -e ".[dev]"
```

### Optional extras

Install additional dependency groups depending on the area you work on:

```bash
pip install -e ".[dev,gui]"   # PySide6 desktop app (loru-gui)
pip install -e ".[api]"       # FastAPI server
pip install -e ".[torch]"     # PyTorch training support
pip install -e ".[voice]"     # pyttsx3 TTS backend
```

## Running checks and tests

CI runs Ruff and pytest on Python 3.11 and 3.12. Run the same checks locally before opening a PR:

```bash
ruff check src tests
pytest -q
```

You can also run the offline smoke demo to verify the CLI pipeline end to end:

```bash
loru demo
```

If you change the PySide6 desktop app, refresh screenshots if needed:

```bash
python scripts/capture_gui_shots.py
```

## Good-first-issue path

If you are new to the codebase:

1. Browse open issues labeled [good first issue](https://github.com/mergeos-bounties/Loru/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
2. Check existing comments and linked PRs on the issue before starting.
3. Run `pytest -q` and `loru demo` locally to confirm a clean baseline.
4. Review the repository layout under `src/loru/` (`cli.py`, `data/`, `infer/`, `models/`, `train/`, `gui/`) and `tests/`.
5. Create a topic branch from `master` and keep your changes scoped to the issue.
6. Add or update unit tests in `tests/` when changing behavior.

## Pull request checklist

- [ ] Branch is up to date with `master` and the PR targets `master`
- [ ] PR description references the issue (for example, `Fixes #<issue-number>`)
- [ ] `ruff check src tests` passes without errors
- [ ] `pytest -q` passes
- [ ] `loru demo` runs cleanly for CLI or pipeline changes
- [ ] Unit tests are added or updated for code changes
- [ ] Command output or screenshots are included for CLI, GUI, or demo changes
- [ ] Consent and license details are documented for any new sign data or recordings

## MergeOS bounty claim flow

Eligible issues pay **MRG** through the MergeOS bounty program. Full policy details are in [docs/BOUNTY.md](docs/BOUNTY.md).

1. Follow https://github.com/mergeos-bounties and star https://github.com/mergeos-bounties/Loru, https://github.com/mergeos-bounties/mergeos, and https://github.com/mergeos-bounties/mergeos-contracts.
2. Comment `I claim this bounty` on the Loru issue.
3. Comment on MergeOS [Claim Token #1](https://github.com/mergeos-bounties/mergeos/issues/1) with a link to the Loru issue.
4. Open a PR to `master` with `Fixes #<issue-number>`.
5. Once reviewed and merged, MRG is credited to `github:<author>` on the MergeOS ledger (25/50/100/200 scale).
