# InterWeave: Bring Human-Object Interactions into 3D Scenes via Hierarchical Motion and Contact Generation: Constructive Lean 4 Universal HOI Contact-Trajectory Partition proving active hand-object contact frames `fCont` plus approach/retreat free-motion frames `fFree` (`fCont + fFree = fTot`) satisfy `fCont <= fTot ∧ fTot - fCont = fFree`

- **Original Paper:** Yukang Gao, Xingyu Chen, Yi Gu, Hanyang Cao, Yangchen Zhou, Fanghai Zhang, Renjing Xu, Lei Han, [arXiv:2612.05040](https://arxiv.org/abs/2612.05040)
- **Date (UTC):** 2026-12-04T19:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82f4a270a9201a5e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_interweave_hoi.py`](src/verify_interweave_hoi.py), [`lean/InterweaveHoi.lean`](lean/InterweaveHoi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yukang Gao, Xingyu Chen, Yi Gu, Hanyang Cao, Yangchen Zhou, Fanghai Zhang, Renjing Xu, Lei Han ([arXiv:2612.05040](https://arxiv.org/abs/2612.05040), *InterWeave: Bring Human-Object Interactions into 3D Scenes via Hierarchical Motion and Contact Generation*) study InterWeave: Bring Human-Object Interactions into 3D Scenes via Hierarchical Motion and Contact Generation.

## Our Verified Contribution

1. **Universal HOI Contact-Trajectory Partition proving active hand-object contact frames `fCont` plus approach/retreat free-motion frames `fFree` (`fCont + fFree = fTot`) satisfy `fCont <= fTot ∧ fTot - fCont = fFree` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (InterWeave 3D Human-Object Interaction Contact-Phase Conservation) (Python `0/0/0`, `82f4a270a9201a5e`):** exact-Q/integer verification.
