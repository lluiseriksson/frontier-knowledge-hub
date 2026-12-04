# SniffQA: Smelling and Reasoning about Hidden Sources in Odor Mixtures: Constructive Lean 4 Universal linear-olfactory mixture conservation proving three nonnegative source concentrations (`c1 + c2 + c3 = cTot`) bound every hidden component (`c1 <= cTot ∧ c2 <= cTot ∧ c3 <= cTot`)

- **Original Paper:** Like Liu, Shriram Damodaran, Soumyaratna Debnath, Jiayi Sun, Lin Wang, [arXiv:2612.02438](https://arxiv.org/abs/2612.02438)
- **Date (UTC):** 2026-12-04T09:44:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1cd8814448d1ceca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sniffqa_odor_mix.py`](src/verify_sniffqa_odor_mix.py), [`lean/SniffqaOdorMix.lean`](lean/SniffqaOdorMix.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Like Liu, Shriram Damodaran, Soumyaratna Debnath, Jiayi Sun, Lin Wang ([arXiv:2612.02438](https://arxiv.org/abs/2612.02438), *SniffQA: Smelling and Reasoning about Hidden Sources in Odor Mixtures*) study SniffQA: Smelling and Reasoning about Hidden Sources in Odor Mixtures.

## Our Verified Contribution

1. **Universal linear-olfactory mixture conservation proving three nonnegative source concentrations (`c1 + c2 + c3 = cTot`) bound every hidden component (`c1 <= cTot ∧ c2 <= cTot ∧ c3 <= cTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SniffQA Hidden-Source Odor-Mixture Concentration Superposition Law) (Python `0/0/0`, `1cd8814448d1ceca`):** exact-Q/integer verification.
