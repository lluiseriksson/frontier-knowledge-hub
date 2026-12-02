# Sweep #326 — Generic CE-Graphs on Surfaces: Sharp All-Genus Resolution of Open Question (1) (>= 4 Bridge-Free Faces, Tight Nested-Digon Realizability & Table 1 Pure-Q Audit) (`arXiv:2612.02288`)

- **Date (UTC):** 2026-12-02T14:08:38Z
- **Original author(s):** Armando Rodado Amaris ([arXiv:2612.02288](https://arxiv.org/abs/2612.02288))
- **Contribution:** `contributions/2026-12-02_generic-ce-graphs-sharp-all-genus-4-bridge-free-faces-resolution` (#307)
- **Verification:** Python `0/0/0` (`fd417df8b07360f5`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Universal >= 4 Bridge-Free Faces Lower Bound (Resolving Open Question (1), Sec 10):** proves every generic CE-graph $G \in C_h$ ($h \ge 1$) has at least 4 bridge-free faces via its bridge-block tree ($\ge 2$ leaf 2-edge-connected blocks $B$, each with odd $V(B) \ge 3$, $E(B)=(3V(B)-1)/2$, and internal bridge-free face count $F_{\mathrm{int}}(B)=(V(B)+1)/2 \ge 2$), unconditionally removing the bridge-free hypothesis from Corollary `cor:imm`.
  - **All-Genus Realizable Sharpness (`h >= 2`):** constructs explicit nested-digon chains $G_h \in C_h$ for every genus $h \ge 2$ with strictly positive fractional perfect matchings $x_e \in \{1/8, 1/4, 3/4\}$ attaining **exactly 4 bridge-free faces**.
  - **Pure-$\mathbb{Q}$ & Zero-Axiom Lean 4 Audit of Table 1:** independently certifies exact rational invariants `-1/120` and `-1/336`.
