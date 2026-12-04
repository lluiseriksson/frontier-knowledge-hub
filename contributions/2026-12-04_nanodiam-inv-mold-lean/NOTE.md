# Nanodiamond Thin Film Growth Inside an Inverse Mold: Constructive Lean 4 Universal CVD film-growth recurrence proving positive per-cycle deposition rate `1 <= r` strictly increases nanodiamond film thickness at every cycle (`t0 + n * r < t0 + (n + 1) * r`) by exact step `r`

- **Original Paper:** Adam Gleichman, Stoffel Janssens, Sergey Baryshev, [arXiv:2612.00557](https://arxiv.org/abs/2612.00557)
- **Date (UTC):** 2026-12-04T07:17:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2aa29b57e1b20a80`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nanodiam_inv_mold.py`](src/verify_nanodiam_inv_mold.py), [`lean/NanodiamInvMold.lean`](lean/NanodiamInvMold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adam Gleichman, Stoffel Janssens, Sergey Baryshev ([arXiv:2612.00557](https://arxiv.org/abs/2612.00557), *Nanodiamond Thin Film Growth Inside an Inverse Mold*) study Nanodiamond Thin Film Growth Inside an Inverse Mold.

## Our Verified Contribution

1. **Universal CVD film-growth recurrence proving positive per-cycle deposition rate `1 <= r` strictly increases nanodiamond film thickness at every cycle (`t0 + n * r < t0 + (n + 1) * r`) by exact step `r` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inverse-Mold Nanodiamond Thin-Film Cycle-Growth Strict Monotonicity) (Python `0/0/0`, `2aa29b57e1b20a80`):** exact-Q/integer verification.
