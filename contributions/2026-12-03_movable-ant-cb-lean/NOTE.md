# Joint Antenna Selection and Codebook Design for Movable Antenna Arrays: Constructive Lean 4 Universal antenna-selection conservation proving selecting `K <= M` active movable ports out of `M` grid positions leaves exact `M - K` inactive candidates (`K + (M - K) = M`)

- **Original Paper:** Amna Irshad, Luca Antonelli, Vitaly Petrov, Luca Sanguinetti, Emil Bj{ö}rnson, [arXiv:2612.01302](https://arxiv.org/abs/2612.01302)
- **Date (UTC):** 2026-12-04T07:17:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d25d689a4d001ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_movable_ant_cb.py`](src/verify_movable_ant_cb.py), [`lean/MovableAntCb.lean`](lean/MovableAntCb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amna Irshad, Luca Antonelli, Vitaly Petrov, Luca Sanguinetti, Emil Bj{ö}rnson ([arXiv:2612.01302](https://arxiv.org/abs/2612.01302), *Joint Antenna Selection and Codebook Design for Movable Antenna Arrays*) study Joint Antenna Selection and Codebook Design for Movable Antenna Arrays.

## Our Verified Contribution

1. **Universal antenna-selection conservation proving selecting `K <= M` active movable ports out of `M` grid positions leaves exact `M - K` inactive candidates (`K + (M - K) = M`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Movable-Antenna Array Subset Selection Complement Conservation) (Python `0/0/0`, `1d25d689a4d001ac`):** exact-Q/integer verification.
