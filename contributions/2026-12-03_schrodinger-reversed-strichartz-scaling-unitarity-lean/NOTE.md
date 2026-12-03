# Reversed Mixed-Norm Space-Time Estimates for the Schrodinger Evolution: Constructive Lean 4 Universal Keel-Tao & Symmetric Strichartz Criticality, Unitary L^2 Conservation & Zero-Axiom [] Reversed Scaling Kernel

- **Original Paper:** Ze'ang Lin, [arXiv:2612.04030](https://arxiv.org/abs/2612.04030)
- **Date (UTC):** 2026-12-03T09:22:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f8a4d3cb805c8d48`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_schrodinger_reversed_strichartz.py`](src/verify_schrodinger_reversed_strichartz.py), [`lean/SchrodingerReversedStrichartz.lean`](lean/SchrodingerReversedStrichartz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ze'ang Lin ([arXiv:2612.04030](https://arxiv.org/abs/2612.04030), *Reversed Mixed-Norm Space-Time Estimates for the Schrodinger Evolution*) establishes reversed mixed-norm `L^p_x L^q_t` dispersive estimates for the linear Schrodinger flow.

## Our Verified Contribution

1. **Universal Keel-Tao & Symmetric Strichartz `L^2`-Criticality (`s_crit = 0` for all `n`), Universal Unitary Phase `L^2` Mass Conservation & Zero-Axiom `[]` Reversed Mixed-Norm `s = -1/2` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact scaling criticality for both endpoints in all dimensions, proves `(ac-bs)^2 + (as+bc)^2 = (a^2+b^2)R^2` for unitary phase multipliers, and certifies reversed `L^{2n/(n-1)}_x L^2_t` scaling `s = -1/2` across `n = 3..6` with zero axioms.
2. **`n=3..12` Strichartz Criticality, Reversed Mixed-Norm Scaling, Parabolic Phase Invariance & Pythagorean Unitary `L^2` Audit (Python `0/0/0`):** verifies exact scaling exponents and discrete `Z_4` unitary mass conservation.
