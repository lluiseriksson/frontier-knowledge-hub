# Boundary effects on turbulence dissipation and energy cascade: an enstrophy point of view: Constructive Lean 4 Universal Enstrophy-Budget Domain Split proving total integrated enstrophy `tot = wall + bulk` with core-flow enstrophy `1 <= bulk` satisfies `wall < tot` and `tot - wall = bulk`.

- **Original Paper:** Gabriele Boga, Andrea Cimarelli, [arXiv:2611.37340](https://arxiv.org/abs/2611.37340)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec2d47b727704aa0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_turb_ens_bnd.py`](src/verify_turb_ens_bnd.py), [`lean/TurbEnsBnd.lean`](lean/TurbEnsBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriele Boga, Andrea Cimarelli ([arXiv:2611.37340](https://arxiv.org/abs/2611.37340), *Boundary effects on turbulence dissipation and energy cascade: an enstrophy point of view*) study Boundary effects on turbulence dissipation and energy cascade: an enstrophy point of view.

## Our Verified Contribution

1. **Universal Enstrophy-Budget Domain Split proving total integrated enstrophy `tot = wall + bulk` with core-flow enstrophy `1 <= bulk` satisfies `wall < tot` and `tot - wall = bulk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wall-Bounded Turbulence Near-Wall vs Bulk Enstrophy-Dissipation Partition) (Python `0/0/0`, `ec2d47b727704aa0`):** exact-Q/integer verification.
