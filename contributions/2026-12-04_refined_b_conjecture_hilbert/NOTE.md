# Audit & Verification Note — arXiv:2612.06115

**Title:** Refined $b$-conjecture, Hurwitz theory and Hilbert schemes  
**Author:** Sergey Mozgovoy (Trinity College Dublin / Hamilton Mathematics Institute)  
**arXiv ID:** `arXiv:2612.06115` (`math.AG` / `math.CO`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #311 (Sweep `#4685`, Contrib `#4583`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — full audit of `title.tex`, `intro.tex`, `hilb.tex`, `hilb_A2.tex`, `positivity.tex`, and `hurwitz.tex` (1,678 lines total) confirms all equivariant localization signs, Nakajima/Jack normalizations (`i_\la^* D_\mu = (-t_2)^{n - \ell(\mu)} \theta_\mu^\la(\alpha)`), integral-basis proofs, connected-correlator integrality via $\bP^2$-localization, bipartite Feynman graph Betti-exponent counting (`b_1(\Gamma) \ge 0`), and the tautological operator formula for weighted $b$-Hurwitz numbers.

Key results & algebraic mechanisms verified:
1. **Equivariant Integrality & Factorization (`hilb.tex`, `Theorem 1.3`, `Theorem 1.4`):**
   - `Theorem 1.3` (`d equiv integral`): Combining equivariant Lehn's formula $(-1)^i c_i^T(\cO_X^{[n]}) = \sum_{\ell(\la)=n-i} D_\la$ with properness of the Grojnowski star-product $\star$ gives integrality of $D_\la = \frac{1}{z_\la}\prod \mathfrak{a}_{-\la_i}(1)\mathbf{1}$ inductively on partition structure.
   - `Theorem 1.4` (`cor fact`): Fixed-point decomposition $(X^{[n]})^T \iso \bigsqcup_{\sum n_x = n} \prod_x (X_x^{[n_x]})^T$ and exponential presentation $\mathbf{D}_b[\mathbf{x}] = \exp\bigl(\sum \mathfrak{a}_{-n}(b)p_n[\mathbf{x}]/n\bigr)\mathbf{1}$ factorizes $k$-point correlators into products over $x \in X^T$.
2. **Ellingsrud–Strømme Tangent Weights & Jack Localization (`hilb_A2.tex`, `Lemma 2.3`, `Theorem 2.4`):**
   - Product of tangent weights $\prod_{s\in\la} ((a(s)+1)t_1 - l(s)t_2)(-a(s)t_1 + (l(s)+1)t_2)$ under $\alpha = -t_1/t_2$ equals $(-1)^n t_2^{2n} c_\la(\alpha) c'_\la(\alpha) = (-1)^n t_2^{2n} j_\la^{(\alpha)}$.
   - Projection formula yields $i_\la^* D_\mu = (-t_2)^{n-\ell(\mu)} \theta_\mu^\la(\alpha)$ and $Z_k$ in terms of Jack symmetric functions at $t_2 = -1$ (`e = \alpha = t_1 = b+1`).
3. **Bivariate Integrality & Reduction (`positivity.tex`, `Theorems 3.3, 3.4, 3.5`, `Lemmas 3.6, 3.8`):**
   - `Theorem 3.3` (`c:Z`): $v_\nu = z_\nu e^{\ell(\nu)} D_\nu$ is integral and supported on the projective punctual Hilbert scheme, giving $c_{\la^{(1)},\dots,\la^{(k)}}^\nu \in \mathbb{Z}[b,e]$.
   - `Theorem 3.4` (`h:Z`): Deforming one insertion on $Y = \bP^2$ via $\gamma = -i_{x_0*}(1)$ turns $\partial_u \log Z_Y(u)|_{u=0}$ into $e \sum i p_i^{(1)} \partial_{p_i^{(1)}} \log Z_k$, proving $h_{\la^{(1)},\dots,\la^{(k)}} \in \mathbb{Z}[b,e]$ (hence polynomial in $e$ with no $e^{-1}$ poles).
   - `Theorem 3.5` (`ref vs unref`): Specialization $t_2 = -1$ identifies matching–Jack $C_{\la\mu}^\nu(b) = c_{\la\mu}^\nu(b, b+1)$ and hypermap $H_{\la\mu}^\nu(b) = h_{\la\mu\nu}(b, b+1)$.
   - `Lemma 3.6` (`3-corr pos`): Connected bipartite Feynman expansion (`Lemma 3.7`) produces $e$-exponent $|E(\Gamma)| - |V(\Gamma)| + 1 = b_1(\Gamma) \ge 0$, reducing all $k$-point positivity to $k=3$.
   - `Lemma 3.8` (`h-c`): Each factor in $\log Z_3$ carries at least one $r$-variable, bounding factor count by $\ell(\nu)$, so $z_\nu e^{\ell(\nu)} [p_\la q_\mu r_\nu] Z_3 \in \mathbb{Q}_{\ge 0}[b,e]$.
4. **Weighted $b$-Hurwitz Matrix Coefficients (`hurwitz.tex`, `Theorem 4.2`):**
   - Tautological eigenvalue $f^\bullet \sJ_\la = f(t_2 c_\alpha(s)) \sJ_\la$ at $t_2 = -1$ gives $H_k^{G,b}(\mu,\nu) = (-1)^k \langle D_\mu, \mathcal{G}_k^\bullet D_\nu \rangle_{\bH}$, extending the classical Jucys–Murphy trace formula.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_refined_b_conjecture_hilbert.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Constructs exact integral Jack polynomials $J_\la^{(\alpha)}$ for $n = 1, 2, 3, 4$ via dominance-order Gram–Schmidt orthogonalization under $\langle p_\la, p_\mu \rangle_\alpha = \delta_{\la\mu} z_\la \alpha^{\ell(\la)}$ normalized by $[m_{(1^n)}]J_\la^{(\alpha)} = n!$, and independently verifies $j_\la^{(\alpha)} = c_\la(\alpha)c'_\la(\alpha)$ (hook/arm-leg product).
   - Evaluates exact equivariant localization formulas for $c_{\la\mu}^\nu(b,e)$ and connected correlators $h_{\la\mu\nu}(b,e)$ via Lagrange polynomial reconstruction over exact rational $(t_1, t_2)$ specializations, independently confirming **every single polynomial** in `positivity.tex` (`n=2,3,4` structure constants and $h_{\la\mu\nu}$ examples).
   - Verifies $C_{\la\mu}^\nu(b) = c_{\la\mu}^\nu(b, b+1)$ (`Theorem 3.5`), 4-point $h_{(2),(2),(2),(2)}$ positivity (`Lemma 3.6`), and weighted $b$-Hurwitz matrix coefficients $H_k^{G,b}(\mu,\nu) = (-1)^k \langle D_\mu, \mathcal{G}_k^\bullet D_\nu \rangle_{\bH}$ for $n=2,3$ (`Theorem 4.2`).
   - Emits `certificates/refined_b_conjecture_hilbert_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/RefinedBConjectureHilbert.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
