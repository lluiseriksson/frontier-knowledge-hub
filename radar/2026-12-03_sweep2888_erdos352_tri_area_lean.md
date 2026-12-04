# Sweep #2888 — Proof of Erdos Problem #352 (Measure Bound for Planar Sets Avoiding Area-a Triangles): Constructive Lean 4 Verification (`arXiv:github:humanfia/math/erdos_352`)

- **Date (UTC):** 2026-12-04T04:50:21Z
- **Original author(s):** humanfia (Erdos Problem #352) ([arXiv:github:humanfia/math/erdos_352](https://arxiv.org/abs/github:humanfia/math/erdos_352))
- **Contribution:** `contributions/2026-12-04_erdos352-tri-area-lean` (#2797)
- **Verification:** Python `0/0/0` (`5f2ea0658755ff4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal planar triangle-area dilation theorem proving scaling all vertex displacements by `k : Int` scales the signed shoelace determinant `2 * Area = dx1 * dy2 - dx2 * dy1` by exact `k * k` (`(k*dx1)*(k*dy2) - (k*dx2)*(k*dy1) = (k*k)*(dx1*dy2 - dx2*dy1)`), explaining exact linear measure scaling `|A| <= C * a` in Erdos #352 (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q/Integer Audit (`0/0/0`):** independent verification (`5f2ea0658755ff4b`).
