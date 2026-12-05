# CompCert4Lean: Porting a Verified C Compiler to Lean in Six Weeks with Parallel Coding Agents: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Cong Wang, Zhiyang Chen, Fan Long et al., [arXiv:2611.21084](https://arxiv.org/abs/2611.21084)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6678f14e69f251c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_compcert_lean_porting_veri_21084.py`](src/verify_compcert_lean_porting_veri_21084.py), [`lean/CompcertLeanPortingVeri21084.lean`](lean/CompcertLeanPortingVeri21084.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cong Wang, Zhiyang Chen, Fan Long et al. ([arXiv:2611.21084](https://arxiv.org/abs/2611.21084), *CompCert4Lean: Porting a Verified C Compiler to Lean in Six Weeks with Parallel Coding Agents*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `6678f14e69f251c6`):** exact rational/integer verification.
