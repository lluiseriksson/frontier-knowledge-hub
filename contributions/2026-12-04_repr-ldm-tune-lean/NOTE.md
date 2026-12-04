# REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models: Constructive Lean 4 Universal Joint-Tuning Loss Contraction proving reducing denoising loss `lDiff' <= lDiff` and representation-reconstruction loss `lRec' <= lRec` under weight `lam` monotonically reduces joint objective `lDiff' + lam * lRec' <= lDiff + lam * lRec`

- **Original Paper:** Haowen Cui, Ge Wu, Shuo Chen, Jiajun Zhu, Chuanye Wang, Bo Dai, Xiang Li, Jun Li, Jian Yang, [arXiv:2612.05496](https://arxiv.org/abs/2612.05496)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17d6fdd65d24b696`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_repr_ldm_tune.py`](src/verify_repr_ldm_tune.py), [`lean/ReprLdmTune.lean`](lean/ReprLdmTune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haowen Cui, Ge Wu, Shuo Chen, Jiajun Zhu, Chuanye Wang, Bo Dai, Xiang Li, Jun Li, Jian Yang ([arXiv:2612.05496](https://arxiv.org/abs/2612.05496), *REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models*) study REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models.

## Our Verified Contribution

1. **Universal Joint-Tuning Loss Contraction proving reducing denoising loss `lDiff' <= lDiff` and representation-reconstruction loss `lRec' <= lRec` under weight `lam` monotonically reduces joint objective `lDiff' + lam * lRec' <= lDiff + lam * lRec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (REPR End-to-End Latent Diffusion Joint-Objective Contraction Bound) (Python `0/0/0`, `17d6fdd65d24b696`):** exact-Q/integer verification.
