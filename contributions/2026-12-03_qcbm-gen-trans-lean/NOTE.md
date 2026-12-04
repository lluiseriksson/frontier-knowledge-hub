# Learning Quantum Circuit Structure for Born Machines with a Generative Transformer: Constructive Lean 4 Universal Born-machine probability-partition and circuit-token monotonicity proving `pHit <= pHit + pMiss` and appending one gate layer (`1 <= g`) strictly increases circuit token count (`L * g < (L + 1) * g`)

- **Original Paper:** Yuma Nakamura, Jen-Yu Chang, Mohammad Ghazi Vakili, Kerem Berk Bozkurt, Nan Yow Chen, Austin H. Cheng, [arXiv:2612.01136](https://arxiv.org/abs/2612.01136)
- **Date (UTC):** 2026-12-04T07:17:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1071a0525ec92432`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcbm_gen_trans.py`](src/verify_qcbm_gen_trans.py), [`lean/QcbmGenTrans.lean`](lean/QcbmGenTrans.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuma Nakamura, Jen-Yu Chang, Mohammad Ghazi Vakili, Kerem Berk Bozkurt, Nan Yow Chen, Austin H. Cheng ([arXiv:2612.01136](https://arxiv.org/abs/2612.01136), *Learning Quantum Circuit Structure for Born Machines with a Generative Transformer*) study Learning Quantum Circuit Structure for Born Machines with a Generative Transformer.

## Our Verified Contribution

1. **Universal Born-machine probability-partition and circuit-token monotonicity proving `pHit <= pHit + pMiss` and appending one gate layer (`1 <= g`) strictly increases circuit token count (`L * g < (L + 1) * g`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generative-Transformer Born-Machine Circuit-Token & Probability-Mass Bound) (Python `0/0/0`, `1071a0525ec92432`):** exact-Q/integer verification.
