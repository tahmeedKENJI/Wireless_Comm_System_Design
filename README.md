# Wireless Comm System Design: ISAC beamforming

Transmit beamforming for an integrated sensing and communication (ISAC) system: a multi-antenna base station (BS) serves four single-antenna ground users and senses one aerial target (a drone) at the same time.

- **Communication goal:** maximize the minimum SINR across the users.
- **Sensing goal:** guarantee a minimum sensing accuracy, measured by the Cramér-Rao bound (CRB) on the target angle.

![System model: 2D ISAC scene with a 35° downtilted ULA, four ground users and a drone target](docs/figures/system_model.svg)

## Progress checklist

- [x] **1. Problem setup:** fix every parameter and assumption ([docs/item_1/01_problem_setup.md](docs/item_1/01_problem_setup.md)). *Complete (revisitable later).*
- [x] **2. System model:** transmit signal, user channels, received signals, radar echo model, CRB derivation ([docs/item_2/02_system_model.md](docs/item_2/02_system_model.md)). *Complete.*
- [ ] **3. Problem formulation:** the optimization problem with its objective and constraints. *Next.*

The solution method comes after item 3.

## Repository layout

| Path | Contents |
|---|---|
| `docs/item_<N>/` | One directory per checklist item, containing the top summary file and dedicated subitem/subtask derivation files |
| `docs/figures/` | Figures, organized per item in `docs/figures/item_<N>/` |
| `docs/references.md` | Papers the work follows |
| `docs/python_environment.md` | Python environment setup |
| `scripts/` | Environment setup, and scripts that reproduce the numbers and figures in the docs |
| `requirements.txt` | Python dependencies |

## Getting started

Set up the Python environment first; see [docs/python_environment.md](docs/python_environment.md) for details and Windows instructions.

```bash
bash scripts/setup_env.sh             # creates .venv and installs requirements.txt
source .venv/bin/activate
python scripts/geometry_check.py      # angles, correlations, link budget
python scripts/draw_system_model.py   # regenerates docs/figures/system_model.svg
```

## Conventions

- Math in the docs is written in GitHub-shielded LaTeX (`` $`...`$ `` inline and top-level unindented ```` ```math ```` blocks), and every symbol is defined where it first appears.
- Only stable commits are pushed.
