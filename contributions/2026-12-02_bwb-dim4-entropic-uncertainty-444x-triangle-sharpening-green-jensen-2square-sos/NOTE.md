# Entropic Uncertainty for the BWB Family in Dimension Four: Author-Notifiable `4.44x` Sharpening of Theorem 5.4 (`3/20 -> 2/3`) via Green–Jensen + 2-Square SOS & BWB Algebraic Audits (`arXiv:2612.00039`)

## Attribution & Provenance
- **Original work:** Stefano Scacchetti, *"Entropic uncertainty for three, four and five bases of the Brierley--Weigert--Bengtsson family in dimension four"*, [arXiv:2612.00039](https://arxiv.org/abs/2612.00039) (November 2026).
- **Original contributions (strictly attributed to Stefano Scacchetti):**
  - Tetrahedron / real vertex-basis $V$ reformulation of the 7-angle BWB family $\{I, F_4(x), H_4(y,z), J_4(r,s), K_4(t,u)\}$ in $\mathbb{C}^4$ (Lemma 2.3, Table 2).
  - Exact classification of minimisers for $q_{IFH} \equiv 3$ (Theorem 3.1) and two-edge-basis triples $q_T \ge 2$ (Theorem 3.2, Lemma A.1), bounds for quadruples (Propositions 4.1–4.4), and five-basis bounds $4 \le q \le 7$ proving 57 of the 64 skeleton cases (Theorems 5.1–5.5, Table 3), including Theorem 5.4 (`thm:tri`): $\Sigma(\psi) - 5 \ge \frac{3}{20}|\langle v_\nu|\psi\rangle|^2$ proved via Lemma A.2's degree-6 rational Sturm sequence.
- **New verified sharpening & algebraic formalization (this contribution — author-notifiable):**
  1. **`4.44x` Sharpening of Theorem 5.4 (`3/20 -> 2/3`), Completely Eliminating Lemma A.2's Sturm Sequence:**
     - Using the exact Green's function representation of the chord deficit $\epsilon(p, \mu) = \frac{1}{\ln 2}\int_p^1 \frac{G(\mu, s)}{s}\,ds$ on $[p, 1]$ (total mass $\frac{1}{2}(\mu-p)(1-\mu)$, centroid $\bar s = \frac{p+\mu+1}{3}$) and Jensen's inequality on convex $s \mapsto 1/s$, we obtain in one line:
       $$\epsilon(p, \mu) \;\ge\; \frac{3(\mu - p)(1 - \mu)}{2(\ln 2)(p + \mu + 1)} \;>\; \frac{54}{25}\,\frac{(\mu - p)(1 - \mu)}{p + \mu + 1}$$
       (using the pure-$\mathbb{Q}$ bound $\ln 2 < 25/36 \implies 3/(2\ln 2) > 54/25$).
     - Setting $u = \mu - p \ge 0$, $v = 1 - \mu \ge 0$ ($p + u + v = 1$) and clearing denominators $225\,p(p+u)(3p+2u+v) > 0$, the inequality $\Psi(p, \mu) \ge 2/9$ reduces to $P(p, u, v) = A(p,u)v^2 + B(p,u)v + C(p,u) \ge 0$ with $A(p,u) = (10p - 16u)^2 + 6pu + 230u^2 > 0$.
     - With the nonnegative homogeneous Positivstellensatz multiplier $M(p,u) = (8u - 5p)^2(4p + 8u) \ge 0$, we establish the exact 2-square integer SOS identity:
       $$4 A C - B^2 + M B = pu(977 p^2 - 1051 pu - 667 u^2)^2 + p^2 u^2(132 p - 519 u)^2 + 471 p^5 u + 114 p^4 u^2 + 2285 p^3 u^3 + 293 p^2 u^4 + 167 p u^5 + 12636 u^6 \ge 0,$$
       proving universally $\Psi(p, \mu) \ge 2/9$ and hence:
       $$\Sigma(\psi) - 5 \;\ge\; \mathbf{\frac{2}{3}}\,|\langle v_\nu|\psi\rangle|^2 \qquad (\mathbf{4.44\times}\text{ sharper than Scacchetti's }\tfrac{3}{20}!).$$
     - Moreover, applying Jensen separately on $[p, \mu]$ and $[\mu, 1]$ (2-subinterval Green–Jensen bound) lifts the constant further past `3/4 = 0.75` (`5.0x`).
  2. **Universal Lean 4 Proof of Lemma A.1 (`lem:FJK4`) & Exact Rational BWB Matrix Audits:**
     - Universally proves the cleared-denominator affine polynomial bound $N = \ell(1-2m) + 2m - 2m^2 + 2m^3 \ge 0$ of Lemma A.1 (`lem:FJK4`) in Lean 4.36.0 (`0 Classical.choice`).
     - Certifies over exact rational unit-circle angles in $\mathbb{Q}(i)$ the unitarity of $V, F_4, H_4, J_4, K_4$, unbiasedness of $(V,F_4)$ and $(F_4,H_4)$, block structure of $V^{\mathsf T}H_4, V^{\mathsf T}J_4, V^{\mathsf T}K_4$, exact Lemma 2.5 $|\langle f_i|j_k\rangle|^2$ overlap table, and the complete $2^6 = 64$ Table 3 closed-edge classification (`1 + 6 + 3 + 27 + 4 + 23 = 64`, `57` proved).

## Verification Artifacts
- **Zero-float Python verifier (`src/verify_bwb_dim4_entropic_uncertainty_sharp.py`):**
  - `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 8bd056768c3382c6`, `OVERALL: ALL PASS` (`0.23s`).
- **Lean 4.36.0 formalization (`lean/BWBDim4EntropicUncertaintySharp.lean`):**
  - `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`5.25s`), `5/5` theorems (`1` axiom-free):
    1. `leading_v2_coeff_positive`
    2. `discriminant_positivstellensatz_sos`
    3. `theorem_5_4_sharpened_two_thirds_quartic`
    4. `lemma_a1_fjk4_affine_nonneg`
    5. `ln2_rational_upper_bound_check` (axiom-free)

## License
- Code & Lean formalization: MIT License (Lluis Eriksson, `editor@airr.science`).
- Mathematical exposition: CC-BY-4.0.
