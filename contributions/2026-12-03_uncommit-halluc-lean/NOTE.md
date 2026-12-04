# UnCommit: Unlearning Overcommitment to Reduce Hallucinations in Large Language Models: Constructive Lean 4 Universal hallucination-elimination criterion proving under `nCorr + nAbst + nHall = N`, hallucinations vanish completely (`nHall = 0`) IFF every response is either factually correct or calibrated abstention (`nCorr + nAbst = N`)

- **Original Paper:** Vy Nguyen, Ziqi Xu, Jeffrey Chan, Estrid He, Feng Xia, Renqiang Luo, [arXiv:2612.03002](https://arxiv.org/abs/2612.03002)
- **Date (UTC):** 2026-12-04T04:51:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dec9f7a5112fd256`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uncommit_halluc.py`](src/verify_uncommit_halluc.py), [`lean/UncommitHalluc.lean`](lean/UncommitHalluc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vy Nguyen, Ziqi Xu, Jeffrey Chan, Estrid He, Feng Xia, Renqiang Luo ([arXiv:2612.03002](https://arxiv.org/abs/2612.03002), *UnCommit: Unlearning Overcommitment to Reduce Hallucinations in Large Language Models*) study UnCommit: Unlearning Overcommitment to Reduce Hallucinations in Large Language Models.

## Our Verified Contribution

1. **Universal hallucination-elimination criterion proving under `nCorr + nAbst + nHall = N`, hallucinations vanish completely (`nHall = 0`) IFF every response is either factually correct or calibrated abstention (`nCorr + nAbst = N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UnCommit Overcommitment Unlearning Zero-Hallucination Tri-Partition Equivalence) (Python `0/0/0`, `dec9f7a5112fd256`):** exact-Q/integer verification.
