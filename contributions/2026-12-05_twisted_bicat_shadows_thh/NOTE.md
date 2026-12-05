# Twisted Bicategorical Shadows and Traces (arXiv:2609.04660)

- **Author:** Zhonghui Sun (Michigan State University)
- **Core Results:**
  - **Group-Indexed Twisted Shadows (`Definitions def:G_twisting_data`, `def:bicat_of_G_twists`, `def:g-twisted-shadow`):** On any bicategory `B` with `G`-twisting data `Theta_A: G -> Pic_B(A)`, constructs the bicategory of `G`-twists `B^{G-tw}` where every ordinary shadow `<<->>` induces `g`-twisted shadows `^g<<M>> := <<^g M>>` invariant under `G`-Morita equivalence and conjugate twists, with twofold twisted cyclicity of order dividing `ord(g)` (`2n`-fold iterate = `id`).
  - **Equivariant `THH_{C_n}` & Twisted Green-Functor `HH` (`Theorems thm:twisted-thh-shadow`, `thm:twisted-HH-shadow`, `Corollary cor:twisted-HH-Green`):** Realizes `THH_{C_n}(R; M)` on `Ho(Bimod / Sp^{C_n})` and `HH^g_V(A; M)` on `Ho(Mod(V))^{G-tw}` (`V = sMack_{C_n}`) as twisted shadows.
  - **Twisted Dennis & Hattori-Stallings Traces:** Orbitwise `g`-twisted Hattori-Stallings traces assemble into a `C_n`-Mackey functor morphism recovering the degree-zero twisted Dennis trace `K_{C_n}(R)^{C_n} -> THH_{C_n}(R)` at orbit `C_n / C_n`.
- **Verification:** `verify_twisted_bicat_shadows_thh.py` + `TwistedBicatShadowsThh.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).