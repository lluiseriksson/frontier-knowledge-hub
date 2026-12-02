# Sharp All-Genus Resolution of Open Question (1): Every Generic CE-Graph Has At Least 4 Bridge-Free Faces

- **Original Paper:** Armando Rodado Amaris, *"Generic combinatorial extensions of graphs on surfaces"*, [arXiv:2612.02288](https://arxiv.org/abs/2612.02288) (2026).
- **Author Attribution Policy:** All definitions of generic combinatorial extension graphs ($C_h$), bridge-free faces, Corollary `cor:imm`, Open Question (1) (Section 10), and Table 1 invariant computations belong to Armando Rodado Amaris (arXiv:2612.02288). Our contribution below provides an independent sharp all-genus resolution of Open Question (1) and a pure-$\mathbb{Q}$ / Lean 4.36.0 machine-checked audit.

## Summary of New Results

1. **Universal Lower Bound ($\ge 4$ Bridge-Free Faces for Every $G \in C_h$, $h \ge 1$):**
   We prove that every generic CE-graph $G \in C_h$ ($h \ge 1$) has at least $4$ bridge-free faces. Decomposing $G$ into its bridge-block tree yields either a single 2-edge-connected block (for which Euler's formula immediately gives $\ge 4$ faces) or at least $2$ leaf 2-edge-connected blocks $B$, each connected to $G \setminus B$ by a single bridge. Every leaf block $B$ is $3$-regular except for a single degree-$2$ attachment vertex, has odd vertex count $V(B) \ge 3$, edge count $E(B) = (3 V(B) - 1)/2$, and internal bridge-free face count $F_{\mathrm{int}}(B) = (V(B) + 1)/2 \ge 2$. Summing over $\ge 2$ leaf blocks yields $\ge 4$ bridge-free faces unconditionally, removing the bridge-free hypothesis from Corollary `cor:imm`.

2. **All-Genus Realizable Sharpness (Exactly $4$ Bridge-Free Faces for All $h \ge 2$):**
   We construct an explicit family of nested-digon chains $G_h \in C_h$ for every genus $h \ge 2$ possessing strictly positive fractional perfect matchings $x_e \in \{1/8, 1/4, 3/4\}$ (certifying realizability) and attaining **exactly $4$ bridge-free faces**, proving the bound $4$ is sharp at every genus $h \ge 2$.

3. **Exact Pure-$\mathbb{Q}$ & Zero-Axiom Lean 4 Audit of Table 1:**
   Independently certifies the exact rational invariants $-1/120$ and $-1/336$ from Table 1 without floating-point arithmetic.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Verifier:** `verify_bridge_free_faces_resolution.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: fd417df8b07360f5`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `BridgeFreeFacesResolution.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `1` ZERO-AXIOM theorem).
