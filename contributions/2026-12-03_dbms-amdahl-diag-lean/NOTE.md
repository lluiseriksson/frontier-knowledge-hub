# Diagnose Before You Tune: Agentic Bottleneck Diagnosis for Database Tuning: Constructive Lean 4 Universal bottleneck-priority equivalence proving halving the diagnosed dominant component beats halving the non-bottleneck component (`tBot + 2*tOther < 2*tBot + tOther`) IFF `tOther < tBot`

- **Original Paper:** Xinyue Yang, Chaozheng Wang, Chen Zheng, Heng Zhang, Yanjun Wu, [arXiv:2612.01313](https://arxiv.org/abs/2612.01313)
- **Date (UTC):** 2026-12-04T02:34:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`267af2b0b5e2dbad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dbms_amdahl_diag.py`](src/verify_dbms_amdahl_diag.py), [`lean/DbmsAmdahlDiag.lean`](lean/DbmsAmdahlDiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyue Yang, Chaozheng Wang, Chen Zheng, Heng Zhang, Yanjun Wu ([arXiv:2612.01313](https://arxiv.org/abs/2612.01313), *Diagnose Before You Tune: Agentic Bottleneck Diagnosis for Database Tuning*) study Diagnose Before You Tune: Agentic Bottleneck Diagnosis for Database Tuning.

## Our Verified Contribution

1. **Universal bottleneck-priority equivalence proving halving the diagnosed dominant component beats halving the non-bottleneck component (`tBot + 2*tOther < 2*tBot + tOther`) IFF `tOther < tBot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Agentic DBMS Bottleneck-First Tuning Amdahl Dominance) (Python `0/0/0`, `267af2b0b5e2dbad`):** exact-Q/integer verification.
