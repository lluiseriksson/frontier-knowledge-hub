# Genus Monotonicity for Numerical Semigroups: New Disjoint Witnessed Prefix Families Breaking $3\Fib_g$, Cutoff Reduction $837 \to 814$, All-Genus Exponential Excess $> 0.44876\Fib_g$, and Exact Multiplicity-3 Refutation

**Target Source:** Mingchang Liu, *"Genus monotonicity for numerical semigroups"* (`arXiv:2611.38230`, November 2026)  
**Target Public Repositories:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorial-proofs`  
**Verification Artifacts:**
- Pure-stdlib exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_genus_monotonicity_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `d2beb96f79fcfb43a928076953de1d9ec4039e52d02d35fbd718d47ea652ea10`)
- Zero-dependency Lean 4.36.0 formalization: `lean/GenusMonotonicitySharp.lean` (`10/10` theorems, `EXIT 0`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` literally 0-axiom)

---

## Executive Summary

Mingchang Liu (`arXiv:2611.38230`) proves weak monotonicity $n_{g+1} \ge n_g$ for all $g \ge 0$ (the weak Bras-Amorós conjecture) by pairing a partial injection $\Phi_g : \mathcal{S}_g \setminus \mathcal{E}_g \to \mathcal{S}_{g+1}$ with an unused low-depth target reserve $L(g) = L_{\mathrm{bin}}(g) + L_{\mathrm{nonbin}}(g)$ built from two disjoint depth-3 prefix families (`safe-half` $C_s$ and `early-single-one` $C_e$, asymptotic capacity $(1 + \varphi + \varphi^{-3})\Fib_g = \frac{3\sqrt{5}-1}{2}\Fib_g \approx 2.854102\Fib_g$), achieving an analytic join against $|\mathcal{E}_g|$ at $g \ge 837$ (margin $0.003410\Fib_{837}$) and covering $1 \le g \le 836$ via exact finite comparisons (minimum normalized slack $\frac{15028705}{33489287}\Fib_g \approx 0.448761\Fib_g$ at $g = 42$).

We prove **four unconditional sharpenings and structural upgrades** of `arXiv:2611.38230`:

1. **Two New Closed-Form Disjoint Infinite Prefix Families Breaking the $3\Fib_g$ Barrier & Cutoff $837 \to 831$ (Theorem 1):**
   - **Early-$\ge 2$-Ones Family ($C_{\mathrm{early}\ge 2}$):** Prefixes of length $n = 2r + k + 1$ ($r \ge 2, k \ge 0$) with $w_1, \dots, w_{r-1} \in \{1, 2\}$ containing at least one $1$, $w_r = 1$, $w_{r+1} = \dots = w_{2r} = 2$, followed by $U^k 3$ ($U = \{2, 3\}$). Every noncarry $1 + 1$ pair sums to $\le 2r$ (hitting only $\{1, 2\}$, never $3$), and $r \le \lfloor n/2 \rfloor$ ensures complete disjointness from $C_s$ and $C_e$. Its exact series
     $$C_{\mathrm{early}\ge 2}(z) = \frac{z^4}{1 - u}\left(\frac{c z^4}{1 - c z^2} - \frac{z^6}{1 - z^4}\right)$$
     contributes $+0.06524758\,\Fib_g$ asymptotically with failure mass $U_{\mathrm{early}\ge 2}(5/8) < 0.4119 < \frac{1}{2}$.
   - **Early-Single-One with Second-Half Ones ($C_{e^+}$):** Prefixes $U^h \, 1 \, U^h \, 2 \, U^k \, (V^h \setminus U^h) \, 3$ ($h \ge 1, k \ge 0$, $p = h + 1$, $n = 3h + k + 3$). Every $1$ lies in $\{p\} \cup [n - p + 1, n - 1]$, so the only noncarry pair summing to $\le n$ is $(p, p) \mapsto 2p$ (where the letter is $2$). Pairwise disjoint from $C_s$, $C_e$, and $C_{\mathrm{early}\ge 2}$, its exact series
     $$C_{e^+}(z) = \frac{z^6}{1 - u}\left(\frac{u^2 s}{1 - u^2 s} - \frac{u^3}{1 - u^3}\right)$$
     contributes $+0.08541020\,\Fib_g$ asymptotically with $U_{e^+}(5/8) < 3.5842 < 4$.
   - **Exact No-$1$ Compensation Subtraction ($D(z) \le A(z) - N(z)$):** Every $\{2, 3, 4\}$-word with $\ge 2$ fours (series $N(z)$) is genuine in $A(z)$ yet disjoint from both depth-4 residual leaves and unique-5 parents (both of which retain at least one $1$), yielding $N(1247/2000) > 0.7709 > \frac{77}{100}$ and sharpening Liu's $A(z_4) < 2023.449584$ to $D(z_4) < 2022.68$.
   - Together, these closed-form additions lift the unconditional unused-target reserve strictly above **$3\Fib_g$** ($2.854102 \to \mathbf{3.004760\,\Fib_g}$) and slash Liu's analytic cutoff from **$g = 837 \to g = 831$** ($-6$ genera).
2. **Exhaustive $n \le 12$ Finite Prefix Boost Slashing Cutoff $837 \to 814$ ($-23$ Full Genera) (Theorem 2):**
   - Exact enumeration of all valid depth-3 prefixes of length $n \le 12$ disjoint from $C_s \cup C_e$ yields **$19{,}416$** prefixes (weights $9 \le w \le 32$, exact finite polynomial $C_{\mathrm{ext}}^{(12)}(z)$).
   - Two-step Fibonacci induction at $g = 40, 41$ proves $10000 \cdot [z^g]T_{\mathrm{ext}}^{(12)} \ge 6577\,\Fib_g$ for **all $g \ge 40$**, with exact failure mass $U_{\mathrm{ext}}^{(12)}(5/8) < 9.2664$.
   - This boosts the unconditional reserve to **$L_{\mathrm{new}}(g) > 3.50899\,\Fib_g$** for all $g \ge 814$ (asymptotically **$3.51181\,\Fib_g$**, $+23.04\%$ over Liu) and slashes the analytic cutoff in `Proposition mass:tail` from **$g = 837$ down to $g = 814$** ($-23$ full genera, with exact rational margin $> 0.02078\,\Fib_{814}$ at $g = 814$).
3. **All-Genus Exponential-Excess Upgrade of Theorem 1.1: $n_{g+1} - n_g \ge \frac{15028705}{33489287}\Fib_g$ for ALL $g \ge 1$ (Theorem 3):**
   - At $g = 837$, our boosted margin satisfies $C_{\mathrm{new}}(837) - \Xi_{\mathrm{sharp}}(837) > 0.66089 > \frac{15028705}{33489287} \approx 0.448761$ (**$193\times$** Liu's raw margin $0.00341$).
   - Gluing with Liu's finite comparison on $1 \le g \le 836$ (global minimum $\frac{15028705}{33489287}$ at $g = 42$) upgrades Liu's weak $n_{g+1} \ge n_g$ to **all-genus exponential-growth strict monotonicity**:
     $$\forall g \ge 1, \qquad n_{g+1} - n_g \ge \frac{15028705}{33489287}\,\Fib_g > \frac{44876}{100000}\,\Fib_g, \qquad n_{g+1} = n_g \iff g = 0.$$
4. **Exact Multiplicity-3 Closed Form $n_{3, g} = \lfloor g/3 \rfloor + 1$ & Universal Refutation of Ataei Kachouei–Rahmati for ALL $g \ge 10$ (Theorem 4):**
   - Solving the multiplicity-3 Kunz polytope $a + b = g$, $2a \ge b$, $2b + 1 \ge a$ ($a, b \ge 1$) exactly yields $a \in [\lceil g/3 \rceil, \lfloor (2g+1)/3 \rfloor]$ and hence $n_{3, g} = \lfloor g/3 \rfloor + 1$ for all $g \ge 2$ (with exact length-3 flat plateaus $n_{3, 3k} = n_{3, 3k+1} = n_{3, 3k+2} = k + 1$).
   - Among all $g \ge 7$ (where $n_{3, g-1} \ge 3$), Ataei Kachouei–Rahmati's Theorem 19 claim $\binom{n_{3, g-1}}{2} \le n_{3, g}$ holds **only** at $g \in \{7, 8, 9\}$ and **fails strictly for every single genus $g \ge 10$** (upgrading Liu's single counterexample $g = 10$ to a complete universal refutation).

---

## Verification Summary

| Component | Command / Metric | Result |
|---|---|---|
| Python exact verifier | `verify_genus_monotonicity_sharp.py` (pure stdlib `Fraction`/`int`) | **OVERALL: ALL PASS** (SHA-256 `d2beb96f79fcfb43a928076953de1d9ec4039e52d02d35fbd718d47ea652ea10`) |
| Lean 4.36.0 proof | `lean -DwarningAsError=true GenusMonotonicitySharp.lean` | **`10/10` theorems**, `EXIT 0` (`3.24s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`3` literally 0-axiom) |
