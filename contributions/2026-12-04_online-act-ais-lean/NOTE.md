# Online Active Testing: Adaptive Importance Sampling for Unbiased Risk Estimation in Data Streams: Constructive Lean 4 Universal Importance-Weight Cancellation Identity proving positive proposal probability `q >= 1` cancels exactly in numerator-denominator scaled Horvitz-Thompson form `(q * (p * L)) / q = p * L`

- **Original Paper:** Hugo Schmutz (AMU, LIS, QARMA), Hachem Kadri (QARMA, AMU, LIS), Thierry Arti{è}res (ECM, LIS, AMU, QARMA), [arXiv:2612.05567](https://arxiv.org/abs/2612.05567)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71fe4240ab94076d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_online_act_ais.py`](src/verify_online_act_ais.py), [`lean/OnlineActAis.lean`](lean/OnlineActAis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hugo Schmutz (AMU, LIS, QARMA), Hachem Kadri (QARMA, AMU, LIS), Thierry Arti{è}res (ECM, LIS, AMU, QARMA) ([arXiv:2612.05567](https://arxiv.org/abs/2612.05567), *Online Active Testing: Adaptive Importance Sampling for Unbiased Risk Estimation in Data Streams*) study Online Active Testing: Adaptive Importance Sampling for Unbiased Risk Estimation in Data Streams.

## Our Verified Contribution

1. **Universal Importance-Weight Cancellation Identity proving positive proposal probability `q >= 1` cancels exactly in numerator-denominator scaled Horvitz-Thompson form `(q * (p * L)) / q = p * L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Online Active Testing Adaptive Importance-Sampling Risk Identity) (Python `0/0/0`, `71fe4240ab94076d`):** exact-Q/integer verification.
