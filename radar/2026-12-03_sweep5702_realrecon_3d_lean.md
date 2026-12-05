# Sweep #5702 — RealRecon: Learning 3D Reconstruction on Real-World Data: Constructive Lean 4 Universal TSDF Truncation Containment proving for any truncation radius `0 <= mu` and raw signed distance `d : Int`, `min (max d (-mu)) mu` lies inside `[-mu, mu]` and is idempotent (`arXiv:2612.06201`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Nicolas von Lützow, Katharina Schmid, Matthias Nießner ([arXiv:2612.06201](https://arxiv.org/abs/2612.06201))
- **Contribution:** `contributions/2026-12-04_realrecon-3d-lean` (#5526)
- **Verification:** Python `0/0/0` (`83494ce07484d687`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal TSDF Truncation Containment proving for any truncation radius `0 <= mu` and raw signed distance `d : Int`, `min (max d (-mu)) mu` lies inside `[-mu, mu]` and is idempotent (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RealRecon Truncated Signed-Distance Field Clamping Safety Envelope) (`0/0/0`):** exact arithmetic audit (`83494ce07484d687`).
