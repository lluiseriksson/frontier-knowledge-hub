# RealRecon: Learning 3D Reconstruction on Real-World Data: Constructive Lean 4 Universal TSDF Truncation Containment proving for any truncation radius `0 <= mu` and raw signed distance `d : Int`, `min (max d (-mu)) mu` lies inside `[-mu, mu]` and is idempotent

- **Original Paper:** Nicolas von Lützow, Katharina Schmid, Matthias Nießner, [arXiv:2612.06201](https://arxiv.org/abs/2612.06201)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83494ce07484d687`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_realrecon_3d.py`](src/verify_realrecon_3d.py), [`lean/Realrecon3d.lean`](lean/Realrecon3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas von Lützow, Katharina Schmid, Matthias Nießner ([arXiv:2612.06201](https://arxiv.org/abs/2612.06201), *RealRecon: Learning 3D Reconstruction on Real-World Data*) study RealRecon: Learning 3D Reconstruction on Real-World Data.

## Our Verified Contribution

1. **Universal TSDF Truncation Containment proving for any truncation radius `0 <= mu` and raw signed distance `d : Int`, `min (max d (-mu)) mu` lies inside `[-mu, mu]` and is idempotent (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RealRecon Truncated Signed-Distance Field Clamping Safety Envelope) (Python `0/0/0`, `83494ce07484d687`):** exact-Q/integer verification.
