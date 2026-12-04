# EasySwitch: Flexible Reference Switching for Long-Horizon Consistent Streaming Avatars: Constructive Lean 4 Universal Reference-Switch Drift Reset Bound proving refreshing avatar reference every `w` frames (`w <= H`) bounds maximum drift `w * dStep <= H * dStep` for any per-frame drift `dStep`

- **Original Paper:** Guangyuan Li, Shuolin Xu, Xiaoda Yang, Lei Zhao, Wei Xing, Xiaobin Hu, Shuicheng Yan, [arXiv:2612.05000](https://arxiv.org/abs/2612.05000)
- **Date (UTC):** 2026-12-04T18:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cfdb671bfae265c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_easyswitch_avt.py`](src/verify_easyswitch_avt.py), [`lean/EasyswitchAvt.lean`](lean/EasyswitchAvt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guangyuan Li, Shuolin Xu, Xiaoda Yang, Lei Zhao, Wei Xing, Xiaobin Hu, Shuicheng Yan ([arXiv:2612.05000](https://arxiv.org/abs/2612.05000), *EasySwitch: Flexible Reference Switching for Long-Horizon Consistent Streaming Avatars*) study EasySwitch: Flexible Reference Switching for Long-Horizon Consistent Streaming Avatars.

## Our Verified Contribution

1. **Universal Reference-Switch Drift Reset Bound proving refreshing avatar reference every `w` frames (`w <= H`) bounds maximum drift `w * dStep <= H * dStep` for any per-frame drift `dStep` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EasySwitch Streaming-Avatar Periodic Reference-Switch Drift Bound) (Python `0/0/0`, `6cfdb671bfae265c`):** exact-Q/integer verification.
