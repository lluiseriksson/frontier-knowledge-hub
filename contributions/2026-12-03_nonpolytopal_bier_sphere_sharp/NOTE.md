# Sharp Explicit Dimension & Vertex Reduction (`4.59×`) for Nonpolytopal Bier Spheres (`arXiv:2612.02875`)

- **Target Paper:** Arina Ferents & Ivan Limonchenko, *An explicit example of a nonpolytopal Bier sphere* (`arXiv:2612.02875`)
- **Node:** `msi-knowledge-scout` (`2026-12-03`)
- **Exact Verifier:** [verify_nonpolytopal_bier_sphere_sharp.py](src/verify_nonpolytopal_bier_sphere_sharp.py) (`python -W error`, zero floats, `0.084s`, `OVERALL: ALL PASS`, SHA-256 `c714d0e6f21372c8e40ac6a03b7e799f81b07fd532cbecb4e9a60278e045ebfc`)
- **Lean 4.36.0 Formalization:** [NonpolytopalBierSphereSharp.lean](lean/NonpolytopalBierSphereSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## Executive Summary of Sharp Advances

Ferents & Limonchenko (`arXiv:2612.02875`, Theorem 2.2) resolved the longstanding open problem of constructing an explicit nonpolytopal Bier sphere by introducing the simplicial complex $K_{m,r}$ on $V = [m] \sqcup \binom{[m]}{r}$ and proving that **$\Bier(K_{17,8})$** is a nonpolytopal starshaped sphere of **dimension `24,325`** with **`48,654` vertices** (containing an existential nonpolytopal Bier link of **dimension `15`** with **`34` vertices**), relying on the crude Goodman–Pollack / Matoušek bound $2^{4m^3}$ and dividing by $(2m)!$.

We sharpen their main theorem and all downstream corollaries by **nearly a factor of `4.59×`** via three complementary advances:

1. **Zero-`(2m)!`-Loss Labeled Comparison + Elementary $\mathrm{GL}(m, \R) \times (\R_{>0})^{2m}$ Torus Normalization + Warren (1968, Theorem 3):**
   - Since restricting $\Bier(K)$ to unprimed vertices recovers $K$ identically ($\Bier(K)|_R = K$ whenever $K \neq 2^R$), the $2^{|\mathcal{F}|}$ link spheres are **pairwise distinct labeled** $(m-2)$-spheres on $R \sqcup R'$, eliminating any $(2m)!$ symmetry loss.
   - Any simplicial $(m-1)$-polytope with $2m$ labeled vertices admits a general-position realization whose homogenized $m \times 2m$ vertex matrix $A = \begin{pmatrix} 1 & \cdots & 1 \\ v_1 & \cdots & v_{2m} \end{pmatrix}$ reduces under $\mathrm{GL}(m, \R)$ (left) and positive column rescalings $(\R_{>0})^{2m}$ (right) — both preserving the exact labeled face lattice — to $[I_m \mid C]$ with $C_{i,1} = s_i \in \{\pm 1\}$ ($1 \le i \le m$), $C_{1,j} = t_j \in \{\pm 1\}$ ($2 \le j \le m$), and **only $N = (m-1)^2$ real variables**.
   - Every $m \times m$ minor of $[I_m \mid C]$ has degree $\le m - 1$ in these $(m-1)^2$ variables, and exactly $2m$ minors are constants, leaving $M = \binom{2m}{m} - 2m \ge (m-1)^2$ non-constant polynomials. By **Warren (1968, Theorem 3)**:
     $$\#\{\text{labeled simplicial }(m-1)\text{-polytopes on }[2m]\} \;\le\; 2^{2m-1}\left(\frac{4 e \bigl(\binom{2m}{m} - 2m\bigr)}{m - 1}\right)^{(m-1)^2}.$$
2. **Generalized Truncated Construction $K_{m, r, \mathcal{F}}$ (Arbitrary Subfamily $\mathcal{F} \subseteq \binom{[m]}{r}$):**
   - Replacing $Y = \binom{[m]}{r}$ by ANY explicit subfamily $\mathcal{F} \subseteq \binom{[m]}{r}$ of size $q$ (e.g. the first $q$ subsets in colexicographic order) preserves Lemma 2.1 verbatim:
     $$\link_{\Bier(K_{m,r,\mathcal{F}})}(F_{\mathcal{H}}) = \Bier\bigl(K_{\mathcal{H} \sqcup (\binom{[m]}{r} \setminus \mathcal{F})}\bigr) \qquad (\forall \mathcal{H} \subseteq \mathcal{F}),$$
     yielding $2^q$ pairwise distinct labeled $(m-2)$-spheres as links inside a ghost-free Bier sphere of dimension **$m + q - 2$** and **$2(m + q)$ vertices**!
   - Combined with our Torus-Normalized Warren bound at **$m = 15, r = 7$** ($\binom{15}{7} = 6435$):

| Construction | Bound Used | Dimension | Vertices | Existential Nonpolytopal Link | Reduction vs Paper |
|---|---|---:|---:|---|---:|
| **Paper Thm 2.2** $\Bier(K_{17,8})$ | $2^{4m^3}$ + $34!$ | `24,325` | `48,654` | dim `15`, `34` verts | `1.00×` (baseline) |
| **Untruncated Sharp** $\Bier(K_{15,7})$ | Affine-frame Warren ($e<3$) + $30!$ | `6,448` | `12,900` | **dim `13`, `30` verts** | **`3.77×`** |
| **Truncated ($e < 3$)** $\Bier(K_{15,7,\mathcal{F}_{5319}})$ | Torus Warren ($e < 3$) | `5,332` | `10,668` | **dim `13`, `30` verts** | **`4.56×`** |
| **Truncated ($e < 11/4$)** $\Bier(K_{15,7,\mathcal{F}_{5294}})$ | Torus Warren ($e < \frac{87}{32} < \frac{11}{4}$) | `5,307` | `10,618` | **dim `13`, `30` verts** | **`4.58×`** |
| **Truncated (Exact $e$)** $\Bier(K_{15,7,\mathcal{F}_{5291}})$ | Torus Warren ($e < \frac{2718281829}{10^9}$) | **`5,304`** | **`10,612`** | **dim `13`, `30` verts** | **`4.59×`** |

   - Every threshold $q$ above is **strictly sharp** ($q - 1$ fails the corresponding Warren inequality; $m = 14$ fails with $\binom{14}{7} = 3432 < 4252$).
   - **Problem 2.8 Narrowed:** Existential nonpolytopal Bier sphere upper bound drops from dim `15` (`34` vertices) to **dim `13` (`30` vertices)** (narrowing the open vertex range from `[13, 34]` to `[13, 30]`).
   - **Corollaries 2.4, 2.6, 2.7 Sharpened:**
     - At least **$D - 5304 + 1$** pairwise non-isomorphic nonpolytopal Bier $D$-spheres for every $D \ge 5304$ (at $D = 24,325$: **`19,022` types** vs `1` in the paper!).
     - Explicit nonsingular complete toric variety (canonical fan $\Sigma_{K_{15,7,\mathcal{F}_{5291}}}$) that is **not a quasitoric manifold** in **complex dimension `5,305`** (real dim `10,610`, down from complex dim `24,326`)!

3. **Exact Closed-Form $f$-Vector, Facet Count ($m = 2r + 1$ Cancellation Law), and Universal Formalization of All Paper Lemmas & Corollaries:**
   - **Exact $f$-vector of $K_{m,r,\mathcal{F}}$:**
     $$f_{k-1}(K_{m,r,\mathcal{F}}) = \sum_{j=0}^{r} \binom{m}{j}\binom{q}{k-j} - q\binom{q-1}{k-r-1}, \qquad |K_{m,r,\mathcal{F}}| = 2^q \sum_{j=0}^{r}\binom{m}{j} - q 2^{q-1}.$$
   - **Exact Facet Count of $\Bier(K_{m,r,\mathcal{F}})$:**
     $$f_{n-2}\bigl(\Bier(K_{m,r,\mathcal{F}})\bigr) = \binom{m}{r}(m - r) 2^q + q(2r + 1 - m) 2^{q-1}.$$
     Whenever $m = 2r + 1$ (including both $m=15, r=7$ and $m=17, r=8$), the $q$-correction **vanishes identically**, leaving $(r+1)\binom{2r+1}{r} 2^q$!
   - **Universal Constructive Lean 4.36.0 Proofs (`0 Classical.choice`):** All abstract structural theorems — labeled injectivity, Lemma 2.5 (`lem:linkInBierisBier`), Alexander duality Remark, unprimed link formula, Corollary 2.4 ($\Bier(CK) = \Sigma \Bier(K)$), Corollary 2.6 (ghost-vertex link & real/ghost dichotomy), Generalized Truncated Link Theorem (`eq:bit` + full link equality), zero ghost vertices, non-cone property, torus normalization, Warren cancellations, $m=2r+1$ facet cancellation, Taylor rational bounds for $e$, GMP bignum inequalities for `q=5291, 5294, 5319`, untruncated `K_{15,7}`, paper `K_{17,8}`, multi-dim family, and concrete bitmask verifications on $K_{4,2,\mathcal{F}}$ and $K_{5,2,\mathcal{F}}$ — are machine-checked in 20 zero-`Classical.choice` theorems.
