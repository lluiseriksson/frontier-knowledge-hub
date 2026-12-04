# What Load-Time Accessibility Checks Miss on Ad-Supported News Sites: Constructive Lean 4 Universal WCAG audit-completeness equivalence proving a single top-level load-time check (`vl`) captures all true screen-reader barriers (`vl + va = vl`) IFF third-party dynamic ad violations vanish (`va = 0`)

- **Original Paper:** Muhammad Hassnain, [arXiv:2612.00612](https://arxiv.org/abs/2612.00612)
- **Date (UTC):** 2026-12-04T04:50:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db8cc81ff8b36624`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wcag_ad_load_miss.py`](src/verify_wcag_ad_load_miss.py), [`lean/WcagAdLoadMiss.lean`](lean/WcagAdLoadMiss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muhammad Hassnain ([arXiv:2612.00612](https://arxiv.org/abs/2612.00612), *What Load-Time Accessibility Checks Miss on Ad-Supported News Sites*) study What Load-Time Accessibility Checks Miss on Ad-Supported News Sites.

## Our Verified Contribution

1. **Universal WCAG audit-completeness equivalence proving a single top-level load-time check (`vl`) captures all true screen-reader barriers (`vl + va = vl`) IFF third-party dynamic ad violations vanish (`va = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ad-Supported News Site Load-Time WCAG Accessibility Undercount Equivalence) (Python `0/0/0`, `db8cc81ff8b36624`):** exact-Q/integer verification.
