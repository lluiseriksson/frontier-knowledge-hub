# From National Outcomes to Product-Level Indicators: Debiased Machine Learning with International Trade Data: Constructive Lean 4 Universal Bilateral Trade-Balance Identity proving product-level exports `expV` and imports `impV` satisfy `min expV impV + Int.natAbs ((expV : Int) - (impV : Int)) = max expV impV`, achieving balanced intra-industry trade iff `expV = impV`.

- **Original Paper:** Quinten De Wettinck, [arXiv:2612.05850](https://arxiv.org/abs/2612.05850)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e731575ee028c6ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dml_trade_prod.py`](src/verify_dml_trade_prod.py), [`lean/DmlTradeProd.lean`](lean/DmlTradeProd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Quinten De Wettinck ([arXiv:2612.05850](https://arxiv.org/abs/2612.05850), *From National Outcomes to Product-Level Indicators: Debiased Machine Learning with International Trade Data*) study From National Outcomes to Product-Level Indicators: Debiased Machine Learning with International Trade Data.

## Our Verified Contribution

1. **Universal Bilateral Trade-Balance Identity proving product-level exports `expV` and imports `impV` satisfy `min expV impV + Int.natAbs ((expV : Int) - (impV : Int)) = max expV impV`, achieving balanced intra-industry trade iff `expV = impV`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (International-Trade Product-Level Export-Import Balance Identity) (Python `0/0/0`, `e731575ee028c6ff`):** exact-Q/integer verification.
