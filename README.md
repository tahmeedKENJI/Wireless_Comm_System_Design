# Wireless Comm System Design: ISAC beamforming

Transmit beamforming for an integrated sensing and communication (ISAC) system: a multi-antenna base station (BS) serves four single-antenna ground users and senses one aerial target (a drone) at the same time.

- **Communication goal:** maximize the minimum SINR across the users.
- **Sensing goal:** guarantee a minimum sensing accuracy, measured by the Cramér-Rao bound (CRB) on the target angle.

## Progress checklist

- [ ] **1. Problem setup:** fix every parameter and assumption ([docs/01_problem_setup.md](docs/01_problem_setup.md)). *In progress.*
- [ ] **2. System model:** transmit signal, user channels, received signals, radar echo model, CRB derivation.
- [ ] **3. Problem formulation:** the optimization problem with its objective and constraints.

The solution method comes after item 3.

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | Setup, derivations and formulation notes, one file per checklist item |
| `docs/references.md` | Papers the work follows |
| `scripts/` | Small scripts that reproduce the numbers quoted in the docs |

## Reproducing the numbers

```bash
pip install numpy
python scripts/geometry_check.py
```

## Conventions

- Math in the docs is written in LaTeX (GitHub renders `$...$` and `$$...$$`), and every symbol is defined where it first appears.
- Only stable commits are pushed.
