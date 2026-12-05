# On the identification of the variation of the volatility process from European option prices: Constructive Lean 4 Universal Butterfly-Strike Telescoping proving ordered option strikes `k1 <= k2 <= k3` satisfy `k1 <= k3` with exact wing-width decomposition `(k2 - k1) + (k3 - k2) = k3 - k1`

- **Original Paper:** Pu Ern Kow, Pu-Zhao Kow, [arXiv:2612.04789](https://arxiv.org/abs/2612.04789)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`68b6b43b0411a190`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_euro_opt_vol_id.py`](src/verify_euro_opt_vol_id.py), [`lean/EuroOptVolId.lean`](lean/EuroOptVolId.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pu Ern Kow, Pu-Zhao Kow ([arXiv:2612.04789](https://arxiv.org/abs/2612.04789), *On the identification of the variation of the volatility process from European option prices*) study On the identification of the variation of the volatility process from European option prices.

## Our Verified Contribution

1. **Universal Butterfly-Strike Telescoping proving ordered option strikes `k1 <= k2 <= k3` satisfy `k1 <= k3` with exact wing-width decomposition `(k2 - k1) + (k3 - k2) = k3 - k1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (European-Option Volatility-Identification Strike-Spread Telescoping) (Python `0/0/0`, `68b6b43b0411a190`):** exact-Q/integer verification.
