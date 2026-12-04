# The Role of Dependence in Locally Private Multi-Sampling: Constructive Lean 4 Universal sequential-composition budget growth proving drawing one additional private sample at positive per-sample budget `1 <= eps` strictly increments cumulative privacy loss (`k * eps < (k + 1) * eps`)

- **Original Paper:** Shahab Asoodeh, [arXiv:2612.00407](https://arxiv.org/abs/2612.00407)
- **Date (UTC):** 2026-12-04T07:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`929f2433de6edfd2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ldp_multisample.py`](src/verify_ldp_multisample.py), [`lean/LdpMultisample.lean`](lean/LdpMultisample.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shahab Asoodeh ([arXiv:2612.00407](https://arxiv.org/abs/2612.00407), *The Role of Dependence in Locally Private Multi-Sampling*) study The Role of Dependence in Locally Private Multi-Sampling.

## Our Verified Contribution

1. **Universal sequential-composition budget growth proving drawing one additional private sample at positive per-sample budget `1 <= eps` strictly increments cumulative privacy loss (`k * eps < (k + 1) * eps`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Locally Private Multi-Sampling Sequential Privacy-Budget Step Law) (Python `0/0/0`, `929f2433de6edfd2`):** exact-Q/integer verification.
