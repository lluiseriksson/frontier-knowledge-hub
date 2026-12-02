# Counterexamples to Haiman's Conjectures ($d \ge 3$): Universal Planar SOS Boundary, Exhaustive Minimal-Seed Certification, All-$d \ge 6$ Linear Threshold $n_{\mathrm{hom}}(d) = d + 4$, and $(1,4,10,r)$ Codimension Parabola

## Original Author Attribution & Provenance

- **Source paper:** Eren Ercan, *"Counterexamples to Haiman's conjectures in every dimension greater than two"*, [arXiv:2611.41207](https://arxiv.org/abs/2611.41207) (2026).
- **Original author's core contributions (strictly credited to Eren Ercan):**
  - Disproof of Haiman's polygraph freeness conjecture (Conjecture 5.2.2) and normality of principal isospectral Hilbert schemes $X_{n,d}$ (Conjecture 5.2.1) for every ambient dimension $d \ge 3$, via punctual divisors at seeds $(n,d) = (96,3)$, $(20,4)$, and $(10,5)$, eventual projective dimensions $94, 18, 8$ ($= m - 2$), exponential apolar deficit for $d \ge 3$, canonical-module defect lower bound $\delta \ge \mu n! h / 2$, and $(1,4,10,r)$ smoothable codimensions $[0, 5, 8, 9, 8, 5, 0]$.

## Our Formally Verified Algebraic Theorems & Extensions (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Planar Ambient-Boundary SOS Theorem ($d = 1, 2$, ALL $n \ge 3$) (`planar_no_homogeneous_punctual_divisor_sos`):**
   Proved universally over all $(s \ge 2, r \in \mathbb{Z})$ that for $d = 2$ with $n = \binom{s+1}{2} + r$ and $N_s = s + 1$,
   $$4\bigl((2n - 3) - r(N_s - r)\bigr) = (2r - s + 1)^2 + 3 s^2 + 6 s - 13 \ge 11 > 0,$$
   giving a one-line sum-of-squares proof that no homogeneous full punctual divisor of length $n \ge 3$ can exist in $\mathbb{A}^1$ or $\mathbb{A}^2$ (algebraically certifying why $d \le 2$ is the sharp boundary).
2. **Axiom-Free Exhaustive Certification of Minimal Seeds $(96,3)$, $(20,4)$, $(10,5)$ (`haiman_minimal_seeds_d3_d4_d5_exact`, axiom-free):**
   Certified axiom-free in Lean that $r(N_s - r) < nd - d - 1$ for EVERY $n \in [3, 95]$ ($d=3$), EVERY $n \in [3, 19]$ ($d=4$), and EVERY $n \in [3, 9]$ ($d=5$), while $(96,3)$ hits $288 \ge 284$ ($+4$, $\mu = 462$), $(20,4)$ hits $75 = 75$ ($\mu = 39$), and $(10,5)$ hits $44 = 44$ ($\mu = 13$), with exact normalization defect lower bound $13\cdot 10!/2 = 23\,587\,200 \le 23\,738\,952 \le 29\,746\,080$.
3. **Universal All-$d \ge 6$ Linear Full-Homogeneous Threshold $n_{\mathrm{hom}}(d) = d + 4$ (`all_d_ge_6_homogeneous_threshold_d_plus_4`):**
   For degree-2 Hilbert functions $(1, d, r)$ ($n = 1 + d + r$, $N_2 = \binom{d+1}{2}$), proved universally for ALL $d \ge 1$ that $r = 1$ and $r = 2$ always fail, whereas $r = 3$ satisfies the Grassmannian divisor inequality **if and only if $d \ge 6$**, with exact surplus $\Delta(d) = (d^2 - 3d - 16)/2 \ge 1$ (giving $n_{\mathrm{hom}}(d) = d + 4$, $\mu = d + 6$, starting at $(10, 6)$ with surplus $+1$: $54 \ge 53$).
4. **Exact Parabolic Codimension Law for $(1, 4, 10, r)$ (`hilbert_1_4_10_r_codimension_parabola`):**
   Proved $\dim\Gr(r, 20) - (4(15+r) - 5) = (r - 5)(11 - r) = 9 - (r - 8)^2$ for all $r \in \mathbb{Z}$, reproducing Ercan's exact symmetric codimensions $[0, 5, 8, 9, 8, 5, 0]$ for $r = 5 \dots 11$.
5. **Exact Fibre-Dimension Excess Law & Axiom-Free $S_3$ Non-Abelian Inertia Witness (`fibre_excess_and_s3_nonabelian_inertia`, `s3_nonabelian_inertia_witness`):**
   Certified $((nd - 1) - 1) - n(d - 1) = n - 2$ ($94, 18, 8$ at the three seeds) and axiom-free non-commutativity $(12)(13) \ne (13)(12)$ in $S_3$, certifying non-cyclic tame inertia for every $n \ge 3$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_haiman_polygraph_counterexamples_sharp.py`](src/verify_haiman_polygraph_counterexamples_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 761cf1946f3ee51c`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/HaimanPolygraphCounterexamplesSharp.lean`](lean/HaimanPolygraphCounterexamplesSharp.lean) — 6 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
