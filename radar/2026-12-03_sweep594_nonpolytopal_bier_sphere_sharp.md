# Sweep #594 — Ferents & Limonchenko (`arXiv:2612.02875`): 4.59× Smaller Explicit Nonpolytopal Bier Sphere

- **Contribution:** `#578` (`contributions/2026-12-03_nonpolytopal_bier_sphere_sharp/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-617` / `LEM-2026-12-03-14762`
- **Target Paper:** Arina Ferents & Ivan Limonchenko, *An explicit example of a nonpolytopal Bier sphere* (`arXiv:2612.02875`)
- **Exact Verifier:** `verify_nonpolytopal_bier_sphere_sharp.py` (`OVERALL: ALL PASS`, `0.084s`, zero floats, SHA-256 `c714d0e6f21372c8e40ac6a03b7e799f81b07fd532cbecb4e9a60278e045ebfc`)
- **Lean 4.36.0 Proof:** `NonpolytopalBierSphereSharp.lean` (20/20 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Sharp Advances
1. **4.59× Dimension & Vertex Reduction (`24,325 -> 5,304`, `48,654 -> 10,612`):** Combining labeled Bier injectivity (zero `(2m)!` loss), elementary $\mathrm{GL}(m,\mathbb{R}) \times (\mathbb{R}_{>0})^{2m}$ torus normalization ($N=(m-1)^2$ free variables, $M=\binom{2m}{m}-2m$ minors of degree $\le m-1$), Warren (1968, Thm 3), and a new Generalized Truncated Construction $K_{m,r,\mathcal{F}}$ cuts the explicit nonpolytopal Bier sphere from $\Bier(K_{17,8})$ (dim `24,325`, `48,654` verts) to $\Bier(K_{15,7})$ (dim `6,448`, `12,900` verts, `3.77×`) and $\Bier(K_{15,7,\mathcal{F}_{5291}})$ (dim **`5,304`**, **`10,612` verts**, `4.59×`), and cuts the existential nonpolytopal link from dim `15` (`34` verts) to **dim `13` (`30` verts)**.
2. **Exact Closed-Form $f$-Vector & Facet Count ($m=2r+1$ Cancellation Law):** Proved $f_{k-1}(K_{m,r,\mathcal{F}}) = \sum_{j=0}^r \binom{m}{j}\binom{q}{k-j} - q\binom{q-1}{k-r-1}$ and $f_{n-2}(\Bier(K_{m,r,\mathcal{F}})) = \binom{m}{r}(m-r)2^q + q(2r+1-m)2^{q-1}$ (vanishing the $q$-correction at all $m=2r+1$).
3. **Sharpened Infinite Families & Toric Manifolds:** $D-5304+1$ pairwise distinct nonpolytopal Bier $D$-spheres for all $D\ge 5304$ (`19,022` at $D=24,325$ vs `1` in paper) and explicit non-quasitoric toric manifold of complex dimension **`5,305`** (vs `24,326`).
4. **Universal Constructive Lean 4 Formalization:** 20/20 theorems (`0 Classical.choice`), proving Lemma 2.5, Alexander duality Remark, Corollaries 2.4 & 2.6, Generalized Truncated Link Theorem, exact Taylor bounds for $e$, and exact GMP bignum thresholds.
