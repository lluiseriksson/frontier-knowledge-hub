# Using Decision Trees and Neural Networks to assess risk factors towards mediation of IP-related disputes: Constructive Lean 4 Universal Mediation Cost-Reduction Bound proving settling `k >= 1` IP disputes via mediation (`cMed < cLit`) strictly reduces aggregate resolution expense `k * cMed < k * cLit` by exact savings `k * (cLit - cMed)`

- **Original Paper:** Spyridon Spyratos, Anton Petrov, Tamar Aanen, Rubén López Smets, [arXiv:2612.05852](https://arxiv.org/abs/2612.05852)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d94c60ef870177a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ip_dispute_med.py`](src/verify_ip_dispute_med.py), [`lean/IpDisputeMed.lean`](lean/IpDisputeMed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Spyridon Spyratos, Anton Petrov, Tamar Aanen, Rubén López Smets ([arXiv:2612.05852](https://arxiv.org/abs/2612.05852), *Using Decision Trees and Neural Networks to assess risk factors towards mediation of IP-related disputes*) study Using Decision Trees and Neural Networks to assess risk factors towards mediation of IP-related disputes.

## Our Verified Contribution

1. **Universal Mediation Cost-Reduction Bound proving settling `k >= 1` IP disputes via mediation (`cMed < cLit`) strictly reduces aggregate resolution expense `k * cMed < k * cLit` by exact savings `k * (cLit - cMed)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IP-Dispute Mediation vs Litigation Cumulative Cost Savings) (Python `0/0/0`, `1d94c60ef870177a`):** exact-Q/integer verification.
