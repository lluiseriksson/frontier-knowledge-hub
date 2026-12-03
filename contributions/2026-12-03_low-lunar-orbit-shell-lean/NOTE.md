# Maintenance-Free Low Lunar Orbit Altitude Shell Coverage: Constructive Lean 4 Universal Eccentric Radial-Span Necessary Coverage Condition (2*a*e >= R_hi - R_lo), Universal Near-Side Tesseral Perilune Safety Margin & Zero-Axiom [] 50--200 km Lunar Kernel

- **Original Paper:** Fu-Yuen Hsiao, Kaiti Wang, Wei-Cheng Chou, [arXiv:2612.03360](https://arxiv.org/abs/2612.03360)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53f922cd718c685e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_low_lunar_orbit_shell.py`](src/verify_low_lunar_orbit_shell.py), [`lean/LowLunarOrbitShell.lean`](lean/LowLunarOrbitShell.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fu-Yuen Hsiao, Kaiti Wang, and Wei-Cheng Chou ([arXiv:2612.03360](https://arxiv.org/abs/2612.03360), *Sampling a prescribed altitude shell with a maintenance-free low lunar orbit*) derive closed-form perilune margin, coverage bounds, and near-side 35 km tesseral offset trade-offs validated across 112 model orbits and GMAT runs.

## Our Verified Contribution

1. **Universal Eccentric-Orbit Shell Coverage Necessary Condition (`r_p <= R_lo ∧ R_hi <= r_a -> R_hi - R_lo <= 2*c`), Universal Tesseral Perilune Safety Margin (`R_M + delta < r_p -> 0 < r_p - delta - R_M`) & Zero-Axiom `[]` 50--200 km Lunar Shell Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact radial coverage requirements and surface-clearance safety.
2. **Exact-Q 50--200 km Lunar Shell (`a = 1862 km`, `span = 150 km`, `margin = 15 km`) Audit (Python `0/0/0`):** certifies exact rational perilune/apolune shell geometry.
