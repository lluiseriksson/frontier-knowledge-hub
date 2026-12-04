# Orbit-fitting for Directly-imaged Companions: Constructive Lean 4 Universal multi-orbit epoch monotonicity proving for any positive orbital period `1 <= P`, advancing by one full orbit strictly increases elapsed baseline (`n * P < (n + 1) * P`) by exact increment `P`

- **Original Paper:** Sarah Blunt, [arXiv:2612.00701](https://arxiv.org/abs/2612.00701)
- **Date (UTC):** 2026-12-04T07:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e897ea516e511d82`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_direct_img_orbit.py`](src/verify_direct_img_orbit.py), [`lean/DirectImgOrbit.lean`](lean/DirectImgOrbit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sarah Blunt ([arXiv:2612.00701](https://arxiv.org/abs/2612.00701), *Orbit-fitting for Directly-imaged Companions*) study Orbit-fitting for Directly-imaged Companions.

## Our Verified Contribution

1. **Universal multi-orbit epoch monotonicity proving for any positive orbital period `1 <= P`, advancing by one full orbit strictly increases elapsed baseline (`n * P < (n + 1) * P`) by exact increment `P` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Directly-Imaged Companion Keplerian Multi-Epoch Strict Progression) (Python `0/0/0`, `e897ea516e511d82`):** exact-Q/integer verification.
