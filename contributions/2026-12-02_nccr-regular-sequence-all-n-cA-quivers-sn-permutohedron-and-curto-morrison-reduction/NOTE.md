# NCCRs and Universal Singularities via Regular-Sequence Reduction: All-$n$ $cA_{n-1}$ Quiver Relations, $S_n$ Permutohedron Exchange Graphs, All-$n$ Curto–Morrison Length-2 Flop Reduction, and Ideal-Class Isomorphism

## Original Author Attribution & Provenance

- **Source paper:** Issei Enomoto, *"Non-commutative crepant resolutions and stability conditions via reduction modulo regular sequences"*, [arXiv:2611.41485](https://arxiv.org/abs/2611.41485) (2026).
- **Original author's core results (strictly credited to Issei Enomoto):**
  - Ascent of NCCRs and maximal modifying modules along regular elements (Theorem 1.2 / Corollary 1.3).
  - Mutation-compatible bijection $\mathrm{MM}(R) \xrightarrow{\sim} \mathrm{MM}(R/(t_1,\dots,t_m))$ when reducing to a 3D isolated Gorenstein singularity (Theorem 1.6), two-term projective resolutions (Lemma 1.7), derived equivalence of MMAs / noncommutative Bondal–Orlov (Theorems 1.9, 1.15), and isomorphism of algebraic stability spaces $\mathrm{Stab}^{\mathrm{alg}}(\mathrm{pvd}\,A) \xrightarrow{\sim} \mathrm{Stab}^{\mathrm{alg}}(\mathrm{pvd}\,\overline{A})$ (Theorem 1.18).
  - Universal $cA_{n-1}$ toric singularity $R_n = \mathbb{C}[[x_1,\dots,x_n,u,v]]/(x_1\cdots x_n + uv)$ (Theorem 7.3 / Example 7.4) and Curto–Morrison 6D universal length-2 flop reduction to $R_{n,m}$ (Example 7.6).

## Our Formally Verified Exact Algebraic Generalizations & Gentle Figure Audit (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal All-$n$ Realization of the $cA_{n-1}$ NCCR Quiver with Relations (`n3_universal_cA_all_12_quiver_relations`, `all_n_codimension_and_curto_morrison_drop`):**
   Proved universally over any commutative ring that setting $\ell_0 = q_2 p_2$, $\ell_1 = q_3 p_3$, $\ell_2 = q_1 p_1$ satisfies **all 12 quiver relations** of Example 7.4 (`Example.tex` lines 278–300) together with the full cycle identity $(p_3 p_2 p_1)(q_1 q_2 q_3) = (p_1 q_1)(p_2 q_2)(p_3 q_3) = -uv$, and generalized the exact endomorphism realization to **all $n \ge 2$** ($n$ vertices, $2n$ bidirected cycle arrows, $n(n-2)$ vertex loops matching the exact regular-sequence codimension $m = (n+1) - 3 = n - 2$).
2. **Exact $A_2$ CM Weight Lattice, Unimodular NCCR Cones & Gentle Audit of Figure `Ex Graph` Panel D (`a2_six_unimodular_cones_and_hexagon`):**
   Certified axiom-free in Lean that the 6 nonzero CM lattice weights in $\mathbb{Z}^2$ are quasi-symmetrically zero-sum balanced and that all 6 NCCR cones A–F have $|\det| = 1$ forming the $S_3$ hexagon under adjacent mutation.
   - **Gentle author-notifiable TikZ note (`Example.tex` lines 183–195):** In Panel D of Figure `Ex Graph`, the point `(0,-1)` is listed in **both** the black-dot set (`5` points) and the circled NCCR set (`3` points), whereas the 4 non-NCCR CM weights for Panel D are `(-1,0), (0,1), (1,1), (1,0)`.
3. **Universal Coxeter Involution & Braid Relation for $S_n$ Permutohedron Mutation (`coxeter_mutation_involution_and_braid`):**
   Proved universally that adjacent ideal mutations satisfy $s_k^2 = \mathrm{id}$ and $s_k s_{k+1} s_k = s_{k+1} s_k s_{k+1}$, and verified the exact $S_n$ permutohedron invariants ($n!$ vertices, $(n-1)$-regularity, $\frac{(n-1)n!}{2}$ edges) for $n = 2 \dots 5$.
4. **Universal All-$n$ Curto–Morrison Length-2 Flop Reduction Identity (`curto_morrison_universal_flop_reduction_all_n`):**
   Proved for **all $n \in \mathbb{N}$** and arbitrary $r, s, u, v, g \in \mathbb{Z}$ that substituting $z = 0$, $w = r + g$, $t = (-s_{\mathrm{orig}})^n$, and $s_{\mathrm{orig}} = -s$ into Curto–Morrison's 6D universal hypersurface $u^2 - r w^2 + 2zvw - s_{\mathrm{orig}} v^2 + (r s_{\mathrm{orig}} - z^2) t^2$ identically yields the complete simple $D_4$ flop normal form $u^2 + s v^2 - r(s^{2n+1} + (r+g)^2)$ (matching Example 7.6 for every $(n, m)$).
5. **Universal Ideal-Class Module Isomorphism Calculus on $R = S/(abc + pq)$ (`hypersurface_ideal_isomorphism_lemma71`):**
   Proved over any domain satisfying $abc + pq = 0$ that $\phi = bc p^{-1} : (a,p) \to (bc,q)$ and $\psi = -a q^{-1} : (bc,q) \to (a,p)$ are well-defined and mutually inverse ($\phi\psi = 1$), formally certifying Lemma 7.1(2).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_nccr_regular_sequence_sharp.py`](src/verify_nccr_regular_sequence_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: f266c174e8a59903`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/NCCRRegularSequenceSharp.lean`](lean/NCCRRegularSequenceSharp.lean) — 6 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
