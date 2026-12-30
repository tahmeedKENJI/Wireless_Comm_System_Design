# Working rules for this repo

- The project is an ISAC transmit beamforming study. Start with `README.md` (checklist) and `docs/item_1/01_problem_setup.md` (all fixed parameters and open decisions).
- Parameters live in `docs/item_1/01_problem_setup.md`. If code needs a value, take it from there; if a value changes, update the doc in the same commit.
- Document every step: one directory `docs/item_<N>/` per checklist item containing the top summary file (`0<N>_<name>.md`) and dedicated `.md` files for each subitem and subtask with complete step-by-step derivations (referenced from the top file). Place scripts in `scripts/` and figures in `docs/figures/item_<N>/`.
- Math in docs: GitHub-shielded LaTeX only (`` $`...`$ `` for inline math, and top-level unindented ```` ```math ```` blocks at column 0 for display equations—never indented inside bullet lists), never plain-text formulas. Define every symbol the first time it appears.
- GitHub-safe LaTeX macros: use alphabetic delimiters (`\lbrace`, `\rbrace`, `\lvert`, `\rvert`, `\lVert`, `\rVert`) instead of `\{`, `\}`, `\|`; use `\text{...}` instead of `\operatorname{...}` and `:=` instead of `\triangleq`.
- Writing style: concise, no filler. Never string items together with " · " separators.
- Branches: Gemini works on `dev_gemini` and pushes only there. `main` accepts pushes from the admin only; the owner merges `dev_gemini` into `main`. Never push to or rewrite `main`.
- Push only stable commits, and only when the owner asks.
- Python with NumPy; CVXPY for convex optimization when solvers are needed.
