# Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents: Constructive Lean 4 Universal Action-ISA Token Savings proving encoding a trajectory with `tIsa` macro-ISA tokens instead of `tRaw = tIsa + tSave` low-level tokens (`1 <= tSave`) across `nEp >= 1` episodes strictly reduces inference cost `nEp * tIsa < nEp * tRaw`

- **Original Paper:** Lei Ye, Xin Li, Annan Wang, Zunhan Wang, Lei Yang, Ziying Song, Jingyang Hu, Xiaotian Chen, Kehua Yang, Chau Yuen, Jie Xiong, Hongbo Jiang, [arXiv:2612.05002](https://arxiv.org/abs/2612.05002)
- **Date (UTC):** 2026-12-04T18:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec6ee10ee9b459a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_manipisa_rob.py`](src/verify_manipisa_rob.py), [`lean/ManipisaRob.lean`](lean/ManipisaRob.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Ye, Xin Li, Annan Wang, Zunhan Wang, Lei Yang, Ziying Song, Jingyang Hu, Xiaotian Chen, Kehua Yang, Chau Yuen, Jie Xiong, Hongbo Jiang ([arXiv:2612.05002](https://arxiv.org/abs/2612.05002), *Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents*) study Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents.

## Our Verified Contribution

1. **Universal Action-ISA Token Savings proving encoding a trajectory with `tIsa` macro-ISA tokens instead of `tRaw = tIsa + tSave` low-level tokens (`1 <= tSave`) across `nEp >= 1` episodes strictly reduces inference cost `nEp * tIsa < nEp * tRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ManipISA Robot-Action ISA Token-Compression Cost Bound) (Python `0/0/0`, `ec6ee10ee9b459a2`):** exact-Q/integer verification.
