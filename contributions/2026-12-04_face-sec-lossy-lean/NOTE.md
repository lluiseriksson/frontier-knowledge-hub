# Unified Physical-Digital Face Security across Lossy Channels: Constructive Lean 4 Universal Cascade Distortion Bound proving physical-capture distortion `dPhys <= ePhys` followed by lossy digital compression `dDig <= eDig` obeys total distortion cap `dPhys + dDig <= ePhys + eDig` with exact safety margin

- **Original Paper:** Wenbo Xu, Ziqi Sheng, Wei Lu, Xiangyang Luo, [arXiv:2612.05590](https://arxiv.org/abs/2612.05590)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0ddd4d3dea235228`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_face_sec_lossy.py`](src/verify_face_sec_lossy.py), [`lean/FaceSecLossy.lean`](lean/FaceSecLossy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenbo Xu, Ziqi Sheng, Wei Lu, Xiangyang Luo ([arXiv:2612.05590](https://arxiv.org/abs/2612.05590), *Unified Physical-Digital Face Security across Lossy Channels*) study Unified Physical-Digital Face Security across Lossy Channels.

## Our Verified Contribution

1. **Universal Cascade Distortion Bound proving physical-capture distortion `dPhys <= ePhys` followed by lossy digital compression `dDig <= eDig` obeys total distortion cap `dPhys + dDig <= ePhys + eDig` with exact safety margin (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unified Physical-Digital Face-Security Lossy-Channel Cascade Bound) (Python `0/0/0`, `0ddd4d3dea235228`):** exact-Q/integer verification.
