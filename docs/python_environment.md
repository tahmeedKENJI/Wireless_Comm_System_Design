# Python environment

The project runs in a virtual environment in `.venv/` at the repo root. A virtual environment keeps this project's packages separate from the system Python and from other projects. `.venv/` is git-ignored, so each machine builds its own.

## Requirements

- Python 3.10 or newer (`python3 --version`, or `py --version` on Windows).
- Git.

## Setup

Run the setup script from the repo root. It checks the Python version, creates `.venv/`, upgrades pip and installs `requirements.txt`.

**Linux, macOS, Git Bash or WSL**

```bash
bash scripts/setup_env.sh
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.\scripts\setup_env.ps1
.\.venv\Scripts\Activate.ps1
```

If PowerShell refuses to run the script, allow local scripts for your user once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Once the environment is active, your prompt shows `(.venv)`. Leave it with `deactivate`.

## Common tasks

| Task | Command |
|---|---|
| Rebuild the environment from scratch | `bash scripts/setup_env.sh --recreate` or `.\scripts\setup_env.ps1 -Recreate` |
| Install new requirements after a pull | Rerun the setup script (it reuses `.venv/`) |
| Check the numbers in the setup doc | `python scripts/geometry_check.py` |
| Regenerate the system model figure | `python scripts/draw_system_model.py` |

## Adding a dependency

1. Install it inside the active environment: `pip install <package>`.
2. Add it to `requirements.txt` with a minimum version, for example `cvxpy>=1.4`.
3. Commit `requirements.txt` together with the code that first uses the package.

## Editors

Point the editor at the environment's interpreter so it uses the same packages:

- VS Code: run "Python: Select Interpreter" and pick `.venv`.
- PyCharm: Settings, then Project, then Python Interpreter, then add the existing `.venv`.

## What git ignores

`.gitignore` excludes virtual environments (`.venv/`, `venv/`, `env/`, `ENV/`), `.env` files, Python caches, build output, notebook checkpoints, simulation output (`results/`, `outputs/`, `.npy`, `.npz`, `.mat`, `.pkl`), logs and editor files. Figures used in the docs live in `docs/figures/` and are tracked.
