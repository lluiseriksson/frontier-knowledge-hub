# Generative-AI Transformation of Banks and Financial Institutions (GTM): Constructive Lean 4 Universal Weakest-Capability Gate Lower-Bound Proof (g * sum w_i <= sum w_i c_i for all nonnegative weights)

- **Original Paper:** Vasyl Lyashkevych, Oleg Illiashenko, Larysa Zomchak, Maksym Azarov, Mariia Lyashkevych, [arXiv:2612.00434](https://arxiv.org/abs/2612.00434)
- **Date (UTC):** 2026-12-03T17:02:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d627c46601078783`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bank_gtm_weakgate.py`](src/verify_bank_gtm_weakgate.py), [`lean/BankGtmWeakgate.lean`](lean/BankGtmWeakgate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vasyl Lyashkevych, Oleg Illiashenko, Larysa Zomchak, Maksym Azarov, Mariia Lyashkevych ([arXiv:2612.00434](https://arxiv.org/abs/2612.00434), *Generative-AI Transformation of Banks and Financial Institutions (GTM)*) formulate a Generalised Transformation Model across 135 countries showing the weakest-capability gate improves out-of-sample fit under 80% of weightings.

## Our Verified Contribution

1. **Universal Weakest-Capability Gate Lower-Bound Proof (g * sum w_i <= sum w_i c_i for all nonnegative weights) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 4-Pillar IMF Weakest-Gate vs Convex Average Audit (Python `0/0/0`, `d627c46601078783`):** exact-Q/integer verification.
