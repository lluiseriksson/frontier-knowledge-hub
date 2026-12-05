# Construction and integration of two-loop local subtraction counterterms for $q\bar{q}\to γ^*γ^*$: Constructive Lean 4 Universal Soft-Collinear Double-Pole Depth proving an `1 <= L`-loop QCD amplitude carries leading IR pole `1 / eps^(2*L)` with strictly even maximal order `(2 * L) % 2 = 0` exceeding `L < 2 * L` (giving `1 / eps^4` at two loops, `L = 2`).

- **Original Paper:** John M. Campbell, R. Keith Ellis, Rayan Haindl, [arXiv:2612.06117](https://arxiv.org/abs/2612.06117)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9203b669aa7c666`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qq_gg_2loop_ct.py`](src/verify_qq_gg_2loop_ct.py), [`lean/QqGg2loopCt.lean`](lean/QqGg2loopCt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John M. Campbell, R. Keith Ellis, Rayan Haindl ([arXiv:2612.06117](https://arxiv.org/abs/2612.06117), *Construction and integration of two-loop local subtraction counterterms for $q\bar{q}\to γ^*γ^*$*) study Construction and integration of two-loop local subtraction counterterms for $q\bar{q}\to γ^*γ^*$.

## Our Verified Contribution

1. **Universal Soft-Collinear Double-Pole Depth proving an `1 <= L`-loop QCD amplitude carries leading IR pole `1 / eps^(2*L)` with strictly even maximal order `(2 * L) % 2 = 0` exceeding `L < 2 * L` (giving `1 / eps^4` at two loops, `L = 2`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Loop QCD Infrared Pole-Order Parity Identity for Local Subtraction) (Python `0/0/0`, `b9203b669aa7c666`):** exact-Q/integer verification.
