# Curriculum proof repair with learned counterexamples: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Yuechun Sun, Jun Yang, Kexin Pei, [arXiv:2611.13627](https://arxiv.org/abs/2611.13627)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bffa7b3a96237505`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_curriculum_proof_repair_le_13627.py`](src/verify_curriculum_proof_repair_le_13627.py), [`lean/CurriculumProofRepairLe13627.lean`](lean/CurriculumProofRepairLe13627.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuechun Sun, Jun Yang, Kexin Pei ([arXiv:2611.13627](https://arxiv.org/abs/2611.13627), *Curriculum proof repair with learned counterexamples*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `bffa7b3a96237505`):** exact rational/integer verification.
