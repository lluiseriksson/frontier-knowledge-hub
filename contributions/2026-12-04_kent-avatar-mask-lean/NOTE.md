# KENT: Accessory-Based Identity Masking for Privacy-Preserving 3D Facial Avatars: Constructive Lean 4 Universal avatar-privacy reduction proving occluding `1 <= m <= V` biometric facial mesh vertices with a 3D accessory strictly decreases exposed identity vertices while conserving mesh size (`V - m < V` and `(V - m) + m = V`)

- **Original Paper:** Dawid Wolkiewicz, Anastasiya Pechko, Przemysław Spurek, Piotr Syga, [arXiv:2612.01474](https://arxiv.org/abs/2612.01474)
- **Date (UTC):** 2026-12-04T09:45:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4165e8a337c08a8a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kent_avatar_mask.py`](src/verify_kent_avatar_mask.py), [`lean/KentAvatarMask.lean`](lean/KentAvatarMask.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dawid Wolkiewicz, Anastasiya Pechko, Przemysław Spurek, Piotr Syga ([arXiv:2612.01474](https://arxiv.org/abs/2612.01474), *KENT: Accessory-Based Identity Masking for Privacy-Preserving 3D Facial Avatars*) study KENT: Accessory-Based Identity Masking for Privacy-Preserving 3D Facial Avatars.

## Our Verified Contribution

1. **Universal avatar-privacy reduction proving occluding `1 <= m <= V` biometric facial mesh vertices with a 3D accessory strictly decreases exposed identity vertices while conserving mesh size (`V - m < V` and `(V - m) + m = V`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KENT 3D-Avatar Accessory Identity-Masking Exposure Reduction) (Python `0/0/0`, `4165e8a337c08a8a`):** exact-Q/integer verification.
