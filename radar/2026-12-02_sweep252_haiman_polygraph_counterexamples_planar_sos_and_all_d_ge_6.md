# Sweep #252 — Counterexamples to Haiman's Conjectures in Every Dimension $d \ge 3$ (`arXiv:2611.41207`)

- **Date (UTC):** 2026-12-02T06:44:58Z
- **Original author:** Eren Ercan ([arXiv:2611.41207](https://arxiv.org/abs/2611.41207))
- **Contribution:** `contributions/2026-12-02_haiman-polygraph-counterexamples-planar-sos-boundary-all-d-ge-6-and-codimension-parabola` (#231)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 761cf1946f3ee51c`; Lean 4.36.0 `6/6`, `0 Classical.choice`, `2` axiom-free):**
  - Universal planar SOS boundary proof $4((2n-3)-r(s+1-r)) = (2r-s+1)^2 + 3s^2 + 6s - 13 \ge 11 > 0$ for all $s \ge 2$.
  - Axiom-free exhaustive verification of minimal seeds `(96,3)`, `(20,4)`, `(10,5)` and exact $(10,5)$ defect lower bound `23587200 <= 23738952 <= 29746080`.
  - Universal all-$d \ge 6$ linear full-homogeneous threshold $n_{\mathrm{hom}}(d) = d + 4$ (`r = 3`, Hilbert `(1, d, 3)`), parabolic codimension law `9 - (r - 8)^2`, and axiom-free $S_3$ non-abelian inertia witness.
