# Consequences of "No Siegel Zeros" (`arXiv:2611.40179v3`): +71.57% Elementary Sharpening of $L(1, (d/\cdot))$ ($6 - 4\sqrt{2}$ vs $1/5$) and Sharpening the Elementary Linnik Exponent From $Q^{138}$ to $Q^{125}$ ($-13$ Full Powers of $Q$)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Andrew Granville, *Consequences of "No Siegel zeros"*, [`arXiv:2611.40179v3`](https://arxiv.org/abs/2611.40179) (2026).

---

## 1. Executive Summary & Honest Scope

Building on OpenAI's proof of the non-existence of Landau–Siegel zeros, Andrew Granville (`arXiv:2611.40179v3`) proves completely elementary bounds including:
- `Corollary 3 (cor:L1)`: $L(1, (d/\cdot)) \ge \frac{1}{5\log|d|}\bigl(1 - O(\frac{\log\log|d|}{\log|d|})\bigr)$ (`0.2000`),
- `Theorem 4 (thm:primeslinnik)`: an elementary explicit Linnik's theorem giving a prime $p \equiv a\pmod Q$ with $p \le Q^{138}$ (via $A = 22, B = 46, x^3 = Q^{138}$).

This contribution independently audits Granville's proof (including `Lemma 7`/`Lemma 8` of the auxiliary matrix proof) and establishes **two strict, completely elementary sharpenings** using zero additional analytic machinery — certified in 100% zero-float exact rational arithmetic and Lean 4.36.0 (`0 Classical.choice`):

### 1. +71.57% Elementary Sharpening of `Corollary 3`: $L(1, (d/\cdot)) \ge \frac{6 - 4\sqrt{2}}{\log|d|}\bigl(1 - o(1)\bigr)$
- **Stage 1 (Retaining $-\log^2 y$ Dropped on Line 292):** Partial summation from $y = |d|(\log|d|)^5$ to $x = |d|^B$ gives $\frac{L(1,\chi)}{4}(\log^2 x - \log^2 y) + o(1)$, not $\frac{L(1,\chi)}{4}\log^2 x + o(1)$. Retaining $-\log^2 y = -\log^2|d|$ immediately boosts $\frac{2B-5}{B^2}$ (max $\frac{1}{5} = 0.2000$ at $B = 5$) to $\frac{2B-5}{B^2 - 1}$ (max $\frac{5-\sqrt{21}}{2} \approx 0.208712$ at $B^* = \frac{5+\sqrt{21}}{2}$, witness $B = 24/5 \implies 115/551 > 5/24$).
- **Stage 2 (Unbalanced Dirichlet Hyperbola Method):** In $\sum_{n\le t}(1*\chi)(n) = \sum_{a\le U}\chi(a)\lfloor t/a\rfloor + \sum_{b\le t/U}\sum_{U < a \le t/b}\chi(a)$, balancing the error $U + \frac{4t\sqrt{|d|}\log|d|}{U}$ at $U = 2\sqrt{t}|d|^{1/4}\sqrt{\log|d|}$ (instead of Granville's balanced $U = \sqrt{t}$) sharpens the error from $O(\sqrt{t|d|}\log|d|)$ to $O(\sqrt{t}|d|^{1/4}\sqrt{\log|d|})$. This lowers the admissible cutoff from $y = |d|(\log|d|)^5$ to **$y = |d|^{1/2}(\log|d|)^4$** (at most one prime $p > y$ divides $d$, contributing $O(|d|^{-1/2}\log|d|) = o(1)$), upgrading `Corollary 3` to
  $$L(1, (d/\cdot)) \;\ge\; \frac{4(2B - 3)}{(4B^2 - 1)\log|d|}\bigl(1 - o(1)\bigr).$$
  We prove via an exact $\mathbb{Z}[\sqrt{2}]$ polynomial identity in Lean 4 that the exact global maximum occurs at $B^* = \frac{3 + 2\sqrt{2}}{2} \approx 2.914214$ with value **$6 - 4\sqrt{2} \approx 0.34314575$** (**+71.57%** above Granville's $1/5$; pure-integer witness $B = 3$ already gives **$\frac{12}{35} \approx 0.342857 > \frac{1}{3}$**!).

### 2. Sharpening Granville's Elementary Linnik Exponent From $Q^{138}$ to $Q^{125}$ ($-13$ Full Powers of $Q$)
- **Observation A (Unused Prime Tail $(x^{\rho_2}, x^3]$):** `Lemma 11 (lem:riemann)` only sums primes up to $x^{\rho_2} = Q^{\rho_2 B}$; primes in $(x^{\rho_2}, x^3]$ are never used anywhere in the proof! Thus Granville's own unedited parameters $(A=22, B=46, \rho_2=2.84)$ already prove $p \le Q^{130.64} < Q^{131}$ ($-7$ powers of $Q$ for free).
- **Observation B (1-Line $\nu = 1$ Sieve Credit + Local Upper-Corner & Largest-Coord Sliver BT + Sharp Closed-Form Antiderivative $\Psi$):**
  1. Keeping the $\nu(k) = 1$ triples already present in `Lemma 11`'s LHS covers half of every $\nu = 1$ triple via the exact pointwise inequality
     $$\mathbf{1}_{\nu = 0} + \frac{1}{2}\mathbf{1}_{\nu = 1} \;\le\; \mathbf{1}_{\cD_1} + \frac{1}{2}\mathbf{1}_{\cD_2} + \frac{1}{2}\mathbf{1}_{\{s_2 > 2s_3 + 1/B\}}$$
     (proved axiom-free in Lean 4 across all admissible Boolean cases).
  2. Applying `Lemma 9 (lem:BTregion)` with local Brun–Titchmarsh constant $A_{\ast,2} = \frac{2B(1-d_2)}{B(1-d_2)-1}$ on $\cR_2$ and largest-coordinate constants $A_{\ast,\cD_1} = \frac{4A}{2A-1}, A_{\ast,\cD_2} = \frac{2(2A+1)}{2A}$ on the slivers.
  3. Replacing Granville's $\log\frac{y}{y-2} \le \frac{2}{y-2}$ with the sharp exact rational antiderivative
     $$\Psi(y) = \frac{4}{9B^3}\left[\frac{(y-1)^2}{2} + 3(y-1) + 2\log(y-1) + \frac{4}{3}\log(y-2) - \frac{2}{3(y-1)}\right]$$
     derived from $\log\frac{y}{y-2} < \frac{2}{y-1} + \frac{2}{3y(y-1)(y-2)}$.
  4. At clean rational parameters $A = 21$, $B = \frac{89}{2} = 44.5$, $d_1 = \frac{11}{100}$, $d_2 = \frac{1}{5}$ ($\rho_2 = \frac{14}{5} = 2.80$, **$\rho_2 B = \frac{623}{5} = 124.6 < 125$**), zero-float exact rational interval arithmetic certifies $\lambda = 0.2216$ with strict positive margin $> 0.001$ and prime density $\sum_{p \le Q^{125}, p \equiv a\,(Q)} \frac{\log p}{p} \ge \frac{\log(Q^{125})}{20000\,\phi(Q)}$ (and $L = 124.155$ at $d_2 = 0.21$).

### 3. Exact Universal Audit of `Lemma 7` & `Lemma 8` (`D < 2R < 2q N_0`)
Proved universally in Lean 4 (`0 Classical.choice`) for every $y \ge 2, N_0 \ge 2, r < y$ ($q = N_0 y + r$).

---

## 2. Machine Verification & Reproducibility

### Exact Zero-Float Python Verifier
- Script: `src/verify_granville_no_siegel_linnik_125.py`
- Run: `python -W error src/verify_granville_no_siegel_linnik_125.py`
- AST audit: `0/0/0` (zero float literals, zero `float()` calls, zero `ast.Div` operators).
- Digest: `SHA256-16: 8117113f1150e548` (`OVERALL: ALL PASS`, `0.17s`).

### Zero-Dependency Lean 4.36.0 Kernel
- File: `lean/GranvilleNoSiegelLinnik125.lean`
- Run: `lean -DwarningAsError=true lean/GranvilleNoSiegelLinnik125.lean`
- Headline theorems (all `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  1. `corollary_L1_sharpening_and_optimality`
  2. `pointwise_nu_sieve_sliver_inequality` (axiom-free!)
  3. `granville_lemma7_lemma8_matrix_surplus`
  4. `linnik_125_exact_parameter_cert` (axiom-free!)
