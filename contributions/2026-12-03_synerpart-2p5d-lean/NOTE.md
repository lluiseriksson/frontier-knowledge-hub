# SynerPart: System-Performance- and Physical-Design-Guided SoC Partitioning for 2.5D Integration: Constructive Lean 4 Universal 2.5D chiplet die-area reduction theorem (`A1 + A2 = Asoc`, `A1, A2 > 0`)

- **Original Paper:** Jinhong Huang, Boxiang Song, Chengkai Zhu, Yiyang Zhao, Liangji Wu, Xiao Tian, [arXiv:2612.03273](https://arxiv.org/abs/2612.03273)
- **Date (UTC):** 2026-12-03T22:41:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39b51d3dc88960e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_synerpart_2p5d.py`](src/verify_synerpart_2p5d.py), [`lean/Synerpart2p5d.lean`](lean/Synerpart2p5d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinhong Huang, Boxiang Song, Chengkai Zhu, Yiyang Zhao, Liangji Wu, Xiao Tian ([arXiv:2612.03273](https://arxiv.org/abs/2612.03273), *SynerPart: System-Performance- and Physical-Design-Guided SoC Partitioning for 2.5D Integration*) study SynerPart: System-Performance- and Physical-Design-Guided SoC Partitioning for 2.5D Integration.

## Our Verified Contribution

1. **Universal 2.5D chiplet die-area reduction theorem (`A1 + A2 = Asoc`, `A1, A2 > 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`SynerPart` 2.5D Chiplet SoC Partitioning: Reticle Die-Area Reduction Theorem) (Python `0/0/0`, `39b51d3dc88960e9`):** exact-Q/integer verification.
