# Sweep #459 — `arXiv:2612.00809` (Representations of $\mathrm{GL}_n$ over $\mathbb{Z}/p^m\mathbb{Z}$ and Supercongruences for Hypergeometric Polynomials)

- **Contrib:** #442 | **OPP:** `OPP-2026-12-02-488` | **LEM:** `LEM-2026-12-02-14738`
- **Authors:** Atsushi Ichino & Kartik Prasanna (`math.RT` / `math.NT`)
- **Contribution:** `contributions/2026-12-02_gln_hypergeometric_supercongruences_sharp/`
- **Milestone:** **`2,000 / 2,000` Zero-`Classical.choice` Lean 4.36.0 Theorem Mega-Milestone (Cycle #152)!**
- **Headline Improvements:**
  - **STRICTLY STRONGER ZERO-DIGIT GAP SUPERCONGRUENCE THEOREM (Sharpening Lemma 3.1, Prop. 3.2, Prop. 2.4 & Theorem 2.1):** extends Lemma 3.1's involution across ALL contiguous indices $f \in [e_0, e_m - 1]$ (including every zero-digit gap in the base-$p$ expansion of $-n+1$), upgrading the cyclotomic modulus to $\prod_{f=e_0}^{e_m-1} \Phi_{p^{f+1}}(q)$ and the supercongruence modulus from $p^m$ to **$\mathbf{p^{e_m - e_0}}$** (verified exact sharp `min_j v_p = e_m - e_0` across all 30 test cases and directly in $\mathbb{Z}[q]$!).
  - **Exponential Summand Reduction in Theorem 2.1 for $\mathrm{GL}_{p^g}$:** for $n=p^g$ ($e_0=0, e_1=g$), already at $m=1$ a **SINGLE** nontrivial harmonic lattice $V_{1, R_g}$ (instead of $2^g - 1$) realizes the trivial $\mathrm{GL}_{p^g}$-module over $\mathbb{Z}/p^g\mathbb{Z}$, witnessed explicitly by $P_0(z) + P_1(z) = p^g(1-z)$.
  - **Universal $(1-z)$ Factorization & Explicit Prop. 3.2 Exponent:** proves $S_{n,p,m}(1) = 0$ identically in $\mathbb{Z}$ (so $(1-z) \mid S_{n,p,m}(z)$), replaces non-effective "$e \gg 0$" by $e_* = \max(e_{\mathrm{size}}, M + v_p(k_{2^m-1}!))$, and certifies Sections 2 & 5 (Weyl dimension, harmonic ODE, Vandermonde, Jantzen sum, Frobenius duality & multiplicity-one binary shift).
  - **Verification:** `verify_gln_hypergeometric_supercongruences_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `fd94997aac39b9a096479c61649103b9a53b59c13d49b1c8a4ddfcc24219e36b`) + `GlnHypergeometricSupercongruencesSharp.lean` (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **`2,000 / 2,000` MEGA-MILESTONE!**).
