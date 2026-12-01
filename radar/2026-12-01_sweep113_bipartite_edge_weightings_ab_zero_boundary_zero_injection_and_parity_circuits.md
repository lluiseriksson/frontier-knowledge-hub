# Radar Sweep #113 — Madarasi–Szeidemann Bipartite Edge-Weightings: Excluded `ab(a+b)=0` Boundary Separation (`arXiv:2611.41853`)

- **Date:** 2026-12-01
- **Target:** Péter Madarasi & Márton Szeidemann, *Proper edge-weightings of bipartite multigraphs* (`arXiv:2611.41853`, Theorem 1 & Section 2.1)
- **Contribution:** [`contributions/2026-12-01_bipartite-edge-weightings-ab-zero-boundary-zero-injection-and-parity-circuits/NOTE.md`](../contributions/2026-12-01_bipartite-edge-weightings-ab-zero-boundary-zero-injection-and-parity-circuits/NOTE.md)
- **Key Breakthroughs:**
  1. **Universal `{0, 1}` Zero-Injection & Uniform-Shift Lifting:** Proves the 4-periodic pendant-path forcing law in Lean 4 ($P_{4m}$ forces root edge weight $0$, $P_{4m+2}$ forces root edge weight $1$), lifting every odd multi-cactus $H$ to infinite cyclic-bridge `{0, 1}`-only obstruction families ($H + k\cdot P_{4m}$ and $H + |V(H)|\cdot P_{4m+2}$, starting at multigraph $K_2^2 + P_4$ on $n=6$ and simple $C_6 + P_4$ on $n=10$), all admitting proper `{-1, 1}`, `{1, 2}`, and `{-1, 3}` weightings.
  2. **Universal `{-1, 1}` Leaf-Pinned Parity-Circuit Obstructions:** Proves in Lean 4 that every leaf-pinned degree-3 vertex on $C_{2r}$ acts as an equality gate ($w(e_L)=w(e_R)$) and every unpinned degree-2 edge acts as a negation gate, yielding infinite cyclic-bridge `{-1, 1}`-only obstructions whenever $2t+1$ isolated unpinned edges remain (starting at $n=6$: $C_4 + 2$ adj leaves, unique simple cyclic-bridge obstruction on $n \le 6$).
  3. **Exact Complete Bipartite Census ($n=2 \dots 6$) & Pairwise Separation:** Exact canonical enumeration (`1, 1, 3, 5, 17` isomorphism classes) certifies exact `{1, 2} == {-1, 3}` agreement and isolates all three distinct obstruction boundaries.
- **Verification:** Python `SHA256-16: d4d679907b787b60` (`0.25s`, `AST 0/0/0`), Lean 4.36.0 `BipartiteBoundaryObstructions.lean` (6/6 theorems, 1 axiom-free, `2.41s`, `0 Classical.choice`).
