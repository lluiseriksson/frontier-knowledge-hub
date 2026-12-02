# Moment Classes in Information Cohomology: Complete Parity Dichotomy of Lemma 4.7, Exact $\dim Q_n^{(2)} = 2^{n-1}$, Lemma 4.9 Degree-Shift Identity, and Non-Measurable Cocycle Separation

## Original Author Attribution & Provenance

- **Source paper:** Vladimir A. Lazovskiy, Victor B. Kazantsev & Sergey V. Stasenko (Moscow Center for Advanced Studies & Lobachevsky State University of Nizhny Novgorod), *"Moment classes in information cohomology: injectivity into functional coefficients"*, [arXiv:2611.41289](https://arxiv.org/abs/2611.41289) (2026).
- **Original authors' core contributions (strictly credited to Lazovskiy, Kazantsev & Stasenko):**
  - Proof of Theorem 1.1 & Corollary 1.2 that $(\mathrm{ev}_\Pi)_*: H^k(S, \mathbb{L}^{(m)}) \to H^k(S, \mathcal{F}_\Pi)$ is injective for all $n \ge 2$, $|\mathcal{Y}_i| \ge 2$, $k \ge 0$, $m \ge 1$, via finite-difference slice annihilators, logarithmic monodromy, product-law tensor operators (Lemma 4.7), and the degree-shift operator $\mathcal{L} = \partial_{\nu_\varnothing} - \frac{1}{2}\sum_C \nu_C \partial^2_{\nu_C}$ (Lemma 4.9), plus Remark 5.4 constructing non-measurable cocycles in $H^1(S, \mathcal{F}) \setminus \mathrm{im}\,H^1(S, \mathbb{L}^{(1)})$.

## Our Formally Verified Exact Algebraic & Combinatorial Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Complete Parity Dichotomy of Lemma 4.7's Compatibility Constant (`lemma47_compat_even_d_always_pos`, `lemma47_compat_odd_d_iff_equal`):**
   Independently verified Boolean-lattice Möbius inversion and the homogeneous solution $\Psi(T) = (d - |T|) r^{d-|T|-1}$ ($r = q/(p+q)$) for $d = 2 \dots 7$, and proved universally over $\mathbb{Z}$ for all $p, q > 0$ that the compatibility numerator $p^{d-1} - (-q)^{d-1}$ satisfies:
   - for **every even $d \ge 2$**, $p^{d-1} + q^{d-1} > 0$ unconditionally (even at uniform $p = q$!);
   - for **every odd $d \ge 3$**, $p^{d-1} - q^{d-1} = 0 \iff p = q$,
   completely explaining Remark 4.11(1)'s uniform-distribution breakdown.
2. **Exact Lemma 4.9 Unit-Coefficient Identity & Top-Group Dimension $\dim Q_n^{(2)} = 2^{n-1}$ (`lemma49_degree_shift_unit_coeff_iff`):**
   Proved $a(3 - a) = 2 \iff a \in \{1, 2\}$ (explaining the unit leading coefficient in $\mathcal{L}\nu^\omega$ for both $a_0 \in \{0, 1\}$), certified $M_2 = \{0\}$ (so $\mathcal{L}(M_3)$ is strictly indispensable at degree $m = 2$), and verified directly over $\mathbb{Q}$ that the $2^{n-1}$ complementary essential degree-2 monomials $\{\nu_C \nu_{[n]\setminus C}\}$ remain linearly independent modulo $\sum_C \nu_C = 0$ ($\dim Q_n^{(2)} = 2^{n-1}$).
3. **Exact Additive-Homomorphism Chain Rule & Axiom-Free Binary Separation Witness (`additive_log_cocycle_chain_rule_2x2`, `remark54_binary_sign_separation_exact`):**
   Formally proved the exact $2\times 2$ joint-law chain rule for any additive $\ell: (\mathbb{Q}_{>0}, \cdot) \to (\mathbb{Q}, +)$, and certified axiom-free that $\ell(2) = 1, \ell(3) = 0$ yields $H_\ell(\frac{1}{2}, \frac{1}{2}) = +1 > 0$ versus $H_\ell(\frac{1}{3}, \frac{2}{3}) = -\frac{2}{3} < 0$ (opposite signs on positive binary laws!).
4. **Gentle Citation Audit Note:** Line 500 contains the placeholder arXiv identifier `arXiv:YYYY.YYYYY` for sister paper `[LKS1]`.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_info_cohomology_injectivity_sharp.py`](src/verify_info_cohomology_injectivity_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 16a348315dac7f50`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/InfoCohomologyInjectivitySharp.lean`](lean/InfoCohomologyInjectivitySharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
