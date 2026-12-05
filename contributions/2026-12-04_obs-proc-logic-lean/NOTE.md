# Understanding the Logic Behind Observed Processes: Constructive Lean 4 Universal Metastable-State Compression proving coarse metastable state count `mMeta < nMicro` strictly compresses microscopic dynamics by `1 <= nMicro - mMeta` states with exact conservation `mMeta + (nMicro - mMeta) = nMicro`

- **Original Paper:** Marcus Weber, Melih Yilmaz, Tayfun Guller, Fazil Safarov, Konstantin Fackeldey, Francesca Felici, Surahit Chewle, [arXiv:2612.05777](https://arxiv.org/abs/2612.05777)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae1ca08927a875ee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_obs_proc_logic.py`](src/verify_obs_proc_logic.py), [`lean/ObsProcLogic.lean`](lean/ObsProcLogic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marcus Weber, Melih Yilmaz, Tayfun Guller, Fazil Safarov, Konstantin Fackeldey, Francesca Felici, Surahit Chewle ([arXiv:2612.05777](https://arxiv.org/abs/2612.05777), *Understanding the Logic Behind Observed Processes*) study Understanding the Logic Behind Observed Processes.

## Our Verified Contribution

1. **Universal Metastable-State Compression proving coarse metastable state count `mMeta < nMicro` strictly compresses microscopic dynamics by `1 <= nMicro - mMeta` states with exact conservation `mMeta + (nMicro - mMeta) = nMicro` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Observed-Process Metastable State-Space Coarse-Graining Law) (Python `0/0/0`, `ae1ca08927a875ee`):** exact-Q/integer verification.
