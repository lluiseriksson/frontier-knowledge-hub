# Audit & Verification Note — arXiv:2612.06070

**Title:** Special values of zeta functions, higher Fitting ideals and the Birch–Tate formula for tori  
**Author:** Xuyang Chen (Fudan University)  
**arXiv ID:** `arXiv:2612.06070` (`math.NT`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #309 (Sweep `#4683`, Contrib `#4581`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — full audit of `Special_Values_and_Higher_Fitting_Ideals.tex` (lines 1–1104) confirms all $2$-primary / odd-primary cohomological comparisons, block-triangular Fitting ideal identities, binomial Kolyvagin-derivative valuations, $p=3$ counterexample calculations disproving Yin's Conjectures 3.1/3.2/4.3, and Yamazaki's $d^4$ norm-trivialization argument for tori.

Key theorems & mechanisms verified from source:
1. **Unconditional Birch–Tate & Rank-Zero Lichtenbaum Formulas (`Theorem 2.1`, `Corollary 2.4`, `Corollary 2.5`, `Proposition 2.6`):**
   - Combining Kurihara's equivariant main theorem (with Brumer–Stark over $\Z$ by Dasgupta–Kakde–Silliman–Wang) and Kolster / Rognes–Weibel at $p=2$ with Wiles at odd $p$ yields, for every totally real $F$ of degree $d$ and integer $a \ge 1$:
     $$\zeta_F(1-2a) = (-1)^{ad} 2^d \frac{\#K_{4a-2}(\OO_F)}{\#K_{4a-1}(\OO_F)}, \qquad |\zeta_F(-1)| = \frac{\#K_2(\OO_F)}{w_2(F)}.$$
   - Exact parity split in $K_{2n-1}(\OO_F)$: $\#K_{2n-1}(\OO_F) = 2^d w_n(F)$ if $n \equiv 2 \pmod 4$ and $w_n(F)$ if $n \equiv 0 \pmod 4$, refining Serre's integrality $w_n(F)|\zeta_F(1-n)|$ with exact $2^d$ factor at $n \equiv 0 \pmod 4$.
   - Higher $2$-primary ordinary \'etale cohomology (`Proposition 2.6`): $H^q(X_2, D_2(n)) \simeq (\Z/2)^d$ for $q \ge 3$ odd and $0$ for $q \ge 2$ even via $C_2$ periodic resolution at the $d$ real places.
2. **Regulator Comparisons & Spherical Disproof (`Section 3`, `Proposition 3.1`):**
   - `Proposition 3.1`: Lichtenbaum's spherical regulator formula fails for EVERY number field $F$ and $n \ge 2$ (for $d_n > 0$ by transcendence of $\pi$; for $d_n = 0$ by factor $2^d \ge 2$).
3. **Abelian Coates–Sinnott Equality & Refinement (`Theorem 4.1`, `Lemma 4.2`, `Corollary 4.3`):**
   - `Lemma 4.2` (`csfittlemma`) + Johnston–Nickel dual Fitting formula yields $\operatorname{Ann}_{\Z[G]}W_n(E)\Theta_S(1-n) = c_n(F)\operatorname{Fitt}^0_{\Z[G]}K_{2n-2}(\OO_{E,S})$ with $c_n(F) = 1$ ($n \equiv 2 \pmod 4$) and $c_n(F) = 2^{d_F}$ ($n \equiv 0 \pmod 4$), proved via the upper block-triangular presentation matrix $\begin{pmatrix} U & B_0 \\ 0 & 2I_{d_F} \end{pmatrix}$ of `res_infty`, establishing the original Coates–Sinnott inclusion unconditionally for all abelian extensions of totally real fields (`Corollary 4.3`).
4. **Yin's Higher Fitting Ideals & $p=3$ Counterexamples (`Theorems 5.1, 5.2, 5.3, 5.5, 5.6`, `Lemma 5.4`):**
   - `Theorem 5.1` (`highermodule`), `Theorem 5.2` (`selmerhigherthm`), `Theorem 5.3` (`yin61`): Singleton auxiliary primes $T = \{v\}$ span all higher Fitting ideals via stacked presentation $\begin{pmatrix} Q \\ \ell_v \end{pmatrix}$ + Chebotarev Nakayama generation; generalized unconditionally (`arbitrary \mu`) to Gambheera–Popescu Selmer modules $P_T$, and lifted to $\Lambda_K$ via $x_a = \gamma^{p^a} - 1 \to 0$.
   - *Counterexamples (`Lemma 5.4`, `Theorems 5.5, 5.6`):* For $p=3$, $K=\Q(\mu_3)$, $m=3^{2N}$: (a) Kolyvagin binomial valuation $v_p\binom{p^{2N}}{i} \ge 2N - v_p(i) \ge N$ for $1 \le i \le p^N$; (b) group norm $\mathcal N_D = \prod_{i=1}^s X_i^{m-1} \in \overline J^2$ in characteristic $3$; (c) exact congruences $(1-19^2)(1-3)\zeta_\Q(-1) = -60 \in 3\Z_3$, $(1-19)L(0,\chi_{-3}) = -6 \in 3\Z_3$, and $3\zeta_\Q(-1)(1-3)(1-7) = -3 \in 3(\Z/3^N)$, showing the Stickelberger/DER ideal lies inside the maximal ideal even when $\operatorname{Fitt}^1 = R$.
5. **Yamazaki's Generalized Birch–Tate Conjecture for Tori (`Theorem 6.1`, `Theorem 6.4`, `Theorem 6.7`):**
   - Two-stage $d^2 \times d^2 = d^4$ norm-extension construction kills $H^1(F,U)$ locally and globally while matching prescribed norm $b \in F^\times$, giving Kahn–Yamazaki motivic symbol comparison `K^T(K) \simeq \bigoplus_p H^1(K, D_{T,p})`, isogeny invariance (`Theorem 6.7`), and full prime-by-prime generalized Birch–Tate via Artin induction $T^m \times P \sim Q$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_special_values_higher_fitting_ideals.py`):**
   - Pure stdlib exact `int` & `fractions.Fraction`.
   - Exact Bernoulli numbers $B_{2a}$ ($a = 1..8$), exact $w_{2a}(\Q)$ from $(\Z/p^b)^\times$-exponent divisibility, verifying Theorem 2.1 / Corollary 2.4 values at $F = \Q$ ($|\zeta_\Q(-1)| = 1/12$, $w_2(\Q) = 24$, $\#K_2(\Z) = 2$, $\#K_3(\Z) = 48$; $n=4$: $w_4(\Q) = 240$, $\zeta_\Q(-3) = 1/120$, $2^1 \#K_6(\Z) = 2$, $\#K_7(\Z) = 240$).
   - Exact Smith/minor check of block-triangular presentation $\begin{pmatrix} U & B_0 \\ 0 & 2I_d \end{pmatrix}$ over $\Z$ confirming $\gcd$ of maximal minors scales by exact $2^d$.
   - Exhaustive check of Kolyvagin binomial valuation $v_p\binom{p^{2N}}{i} \ge 2N - v_p(i) \ge N$, explicit $\mathbb{F}_3[X_1,\dots,X_s]/(X_i^m)$ computation of $\mathcal N_D = \prod X_i^{m-1}$ for $m=9$, exact numerical checks of Theorems 5.5–5.6 (`-360, -60, -6, -3`), and finite $k_v$-module $\operatorname{Frob}_v - 1$ kernel=cokernel check.
   - Emits `certificates/special_values_higher_fitting_ideals_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/SpecialValuesHigherFittingIdeals.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
