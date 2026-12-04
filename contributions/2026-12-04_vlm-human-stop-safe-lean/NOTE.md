# Can VLMs Reason When to Stop for Human Safety?: Constructive Lean 4 Universal human-safety stopping criterion proving whenever reaction plus braking distance stays strictly below human distance (`dRe + dBr < dHum`), residual stopping clearance is strictly positive (`1 <= dHum - (dRe + dBr)`)

- **Original Paper:** Ryo Hachiuma, Arun George Zachariah, Barnaby Simkin, Jibin Rajan Varghese, Fu-En Yang, Chi-Pin Huang, [arXiv:2612.00917](https://arxiv.org/abs/2612.00917)
- **Date (UTC):** 2026-12-04T12:05:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7290ecaed5d424c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_human_stop_safe.py`](src/verify_vlm_human_stop_safe.py), [`lean/VlmHumanStopSafe.lean`](lean/VlmHumanStopSafe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryo Hachiuma, Arun George Zachariah, Barnaby Simkin, Jibin Rajan Varghese, Fu-En Yang, Chi-Pin Huang ([arXiv:2612.00917](https://arxiv.org/abs/2612.00917), *Can VLMs Reason When to Stop for Human Safety?*) study Can VLMs Reason When to Stop for Human Safety?.

## Our Verified Contribution

1. **Universal human-safety stopping criterion proving whenever reaction plus braking distance stays strictly below human distance (`dRe + dBr < dHum`), residual stopping clearance is strictly positive (`1 <= dHum - (dRe + dBr)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM Human-Safety Stopping-Distance Clearance Buffer) (Python `0/0/0`, `7290ecaed5d424c7`):** exact-Q/integer verification.
