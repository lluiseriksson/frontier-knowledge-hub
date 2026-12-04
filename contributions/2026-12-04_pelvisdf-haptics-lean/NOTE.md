# PelviSDF: Pelvic Bone Signed Distance Fields from CT for Real-Time Haptics and Surgical Planning: Constructive Lean 4 Universal haptic contact-penetration law proving any interior bone-contact point (`dIn < 0` on `Int`) yields strictly positive penetration depth `1 <= -dIn`, and separates strictly from any exterior free-space point `0 < dOut` by `dOut - dIn = dOut + (-dIn)`

- **Original Paper:** Ioanna Stagona, Konstantinos Moustakas, [arXiv:2612.02386](https://arxiv.org/abs/2612.02386)
- **Date (UTC):** 2026-12-04T09:44:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`94b99a9beb8eeca7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pelvisdf_haptics.py`](src/verify_pelvisdf_haptics.py), [`lean/PelvisdfHaptics.lean`](lean/PelvisdfHaptics.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ioanna Stagona, Konstantinos Moustakas ([arXiv:2612.02386](https://arxiv.org/abs/2612.02386), *PelviSDF: Pelvic Bone Signed Distance Fields from CT for Real-Time Haptics and Surgical Planning*) study PelviSDF: Pelvic Bone Signed Distance Fields from CT for Real-Time Haptics and Surgical Planning.

## Our Verified Contribution

1. **Universal haptic contact-penetration law proving any interior bone-contact point (`dIn < 0` on `Int`) yields strictly positive penetration depth `1 <= -dIn`, and separates strictly from any exterior free-space point `0 < dOut` by `dOut - dIn = dOut + (-dIn)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PelviSDF Surgical-Haptics Signed-Distance Penetration-Depth Positivity) (Python `0/0/0`, `94b99a9beb8eeca7`):** exact-Q/integer verification.
