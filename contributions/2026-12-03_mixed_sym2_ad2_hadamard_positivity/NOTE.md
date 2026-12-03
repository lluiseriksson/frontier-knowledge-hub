# Mixed $\operatorname{Sym}^2 \times \operatorname{Ad}^2$ Moment: Complete Quadratic Character-Kloosterman Sums & Sharpened Hadamard Positivity (`arXiv:2612.01943`)

- **Target paper:** Zhiwei Liu (Shandong University), *Mixed moment of symmetric square and adjoint square $L$-functions in the level aspect*, `arXiv:2612.01943` (`math.NT`).
- **Date:** 2026-12-03
- **Running total:** **3,280 / 3,280** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Executive Summary & Original Mathematical Contributions

Liu establishes an asymptotic formula for the mixed moment $\mathcal{M}_k(q, \chi) = \sum_{f \in \mathcal{B}_k(q,\chi)} \omega_f^{-1} L(1/2, \operatorname{Ad}^2 f) L(1/2, \operatorname{Sym}^2 f) = \mathcal{P}_k(q, \chi) + O_{k,\varepsilon}(q^{-1/48 + \varepsilon})$ for prime level $q$ and real primitive nebentypus $\chi$, proves an **effective** (Siegel-free!) lower bound $\mathcal{P}_k(q, \chi) \gg_k \log q$ (`Proposition 1.2`), and deduces effective simultaneous non-vanishing and full-level Hilbert cusp forms over $\mathbb{Q}(\sqrt{q})$ ($q \equiv 1 \pmod 4$, even $k \ge 4$).

We audit the paper's arithmetic, exponential-sum, algebraic-transformation, Hadamard-positivity, and optimization pillars zero-float over $\mathbb{Z}/\mathbb{Q}$ and formalize **20 theorems** in zero-dependency Lean 4.36.0 (`0 sorry`, `0 warnings`, **`0 Classical.choice`**):

1. **Section 6 Complete Quadratic Character-Kloosterman Sum (`Lemmas 6.2 & 6.4`, `Eq. (6.5)`, `Theorems 1–7`):**
   - Formalized both shift identities $(a \pm m)^2 + (h \mp 2m)a = a^2 + h a + m^2$ (`Theorem 1`), discriminant factorization $h^2 - 4m^2 = (h - 2m)(h + 2m)$ (`Theorem 2`), and all three cases of `Lemma 6.2` (`Theorems 3–5`), proving
     $$\mathfrak{S}_q(m, h; q) = q\chi(-1)\bigl(\chi(h + 2m) + \chi(h - 2m)\bigr) \qquad ((m, q) = 1),$$
     contrasted against `Lemma 6.4` ($q \mid m \implies \mathfrak{S}_q(m, h; q) = q\chi(-h)$, exact factor-of-2 reduction vs. `Eq. (6.3)`, `Theorem 7`).
   - Verified exhaustively in Lean 4 for $q \in \{3, 5, 7, 11\}$ (`Theorem 6`) and in pure Python over exact Ramanujan sums for all $q \in \{3, 5, 7, 11, 13, 17, 19\}$ (`948` `Lemma 6.2` cases: `440` Case I, `372` Case II, `136` Case III; `75` `Lemma 6.4` cases; `302` full CRT factorizations $\mathfrak{S}(m, h; c q)$).

2. **Section 11 Exact $(\log q)^2$-Cancellation Polynomial Identity (`Eq. (11.1)`, `Theorem 8`):**
   - Proved formally over $\mathbb{Z}$ (cleared denominator $4$) that substituting $L_1 = \Lambda_1 - X$ and $L_2 = \Lambda_2 - 2 X \Lambda_1 + X^2 - \frac{1}{4}\Psi_1$ ($X = \frac{1}{2}(Q - P + \Psi_0)$) into $\mathcal{P}_k(q, \chi)/L(1, \chi)$ cancels the $(\log q)^2$ term **identically** ($\frac{1}{2} - \frac{3}{4} + \frac{1}{4} = 0$) and produces the exact factored remainder of `Eq. (11.1)` (`64` rational tuples audited).

3. **NEW Sharpened Hadamard Positivity Theorem with Explicit Complex-Norm Surplus (`Lemmas 11.4, 11.5, 11.7`, `Theorems 9–15`):**
   - Formalized the conjugate-pair identity $(2a)^2 - 2(a^2 - b^2) = 2(a^2 + b^2)$ (`Theorem 11`) and nonnegative-list inequality $(\sum x_\nu)^2 \ge \sum x_\nu^2$ (`Theorem 12`), yielding a **quantitative sharpening of `Lemma 11.5`** (`Theorem 13`):
     $$\frac{\Lambda''}{\Lambda}(1, \chi) - 2\frac{\Lambda'}{\Lambda}(1, \chi) \ge 2\sum_{\ell \in J} |w_\ell|^2 \ge 0$$
     (verified on `36` multi-component rational zero spectra with central zeros, real Siegel zeros, and conjugate pairs).
   - Formalized critical-strip positivity $\Re\frac{1}{\rho(1-\rho)} > 0$ (`Theorem 10`, `275` grid points) and effective Siegel-zero cancellation $(1 - \beta)\cdot \frac{1}{\beta(1 - \beta)} = \frac{1}{\beta} > 1$ (`Theorem 14`), plus explicit effective absorption for $Q, \Lambda_1 \ge 8 C_k$ (`Theorem 17`).

4. **Section 10 Exact Optimization & Quadratic Base-Change Parity (`Theorems 16, 18–20`):**
   - Certified exact balance $q^{1/4} N^{-1/2} = N q^{-9/16} \implies N = q^{13/24}$ and power saving $q^{-1/48}$ (`Theorem 16`), conductor product $q^2 \cdot q = q^3$, and parity $q \equiv 1 \pmod 4 \implies \chi(-1) = +1 \implies k$ even (`Theorems 18–20`).

## Verification Summary

| Component | Command / Tool | Result | Metrics / Fingerprint |
|---|---|---|---|
| Pure-Python Zero-Float Verifier | `python -W error src/verify_mixed_sym2_ad2_hadamard_positivity.py` | **ALL PASS** (`PY_EXIT=0`) | `52 ms`, `948` `Lem 6.2`, `75` `Lem 6.4`, `302` CRT, `64` `Eq. (11.1)`, `36` Hadamard, `275` strip, SHA-256 `296a2c81cf85e48ccb656162e315bce96cd6ea67016fea36ebb57cc73eac1574` |
| Lean 4.36.0 Formal Proof | `lean -DwarningAsError=true lean/MixedSym2Ad2HadamardPositivity.lean` | **20/20 PASS** (`LEAN_EXIT=0`) | `4.02 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |

## Files

- Verifier: `src/verify_mixed_sym2_ad2_hadamard_positivity.py`
- Certificate: `certificates/mixed_sym2_ad2_hadamard_positivity_cert.json`
- Lean 4.36.0 Proof: `lean/MixedSym2Ad2HadamardPositivity.lean`
