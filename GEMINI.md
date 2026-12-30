# Working rules for this repo

- The project is an ISAC transmit beamforming study. Start with `README.md` (checklist) and `docs/01_problem_setup.md` (all fixed parameters and open decisions).
- Parameters live in `docs/01_problem_setup.md`. If code needs a value, take it from there; if a value changes, update the doc in the same commit.
- Document every step: one file in `docs/` per checklist item, with scripts in `scripts/` reproducing all numbers and figures.
- Math in docs: GitHub-shielded LaTeX only (`` $`...`$ `` for inline math, fenced ```` ```math ```` blocks for display equations), never plain-text formulas. Define every symbol the first time it appears.
- GitHub-safe LaTeX macros: use alphabetic delimiters (`\lbrace`, `\rbrace`, `\lvert`, `\rvert`, `\lVert`, `\rVert`) instead of `\{`, `\}`, `\|`; use `\text{...}` instead of `\operatorname{...}` and `:=` instead of `\triangleq`.
- Writing style: concise, no filler. Never string items together with " · " separators.
- Branches: Gemini works on `dev_gemini` and pushes only there. `main` accepts pushes from the admin only; the owner merges `dev_gemini` into `main`. Never push to or rewrite `main`.
- Push only stable commits, and only when the owner asks.
- Python with NumPy; CVXPY for convex optimization when solvers are needed.
