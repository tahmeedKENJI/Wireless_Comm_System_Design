# Working rules for this repo

- The project is an ISAC transmit beamforming study. Start with `README.md` (checklist) and `docs/01_problem_setup.md` (all fixed parameters and open decisions).
- Parameters live in `docs/01_problem_setup.md`. If code needs a value, take it from there; if a value changes, update the doc in the same commit.
- Math in docs: LaTeX only (`$...$`, `$$...$$`), never plain-text formulas or code blocks for math. Define every symbol the first time it appears.
- Writing style: concise, no filler. Never string items together with " · " separators.
- Push only stable commits, and only when the owner asks. Keep work-in-progress on a branch.
- Python with NumPy; CVXPY for convex optimization when solvers are needed.
