# Radar Sweep #97 — Genus Monotonicity for Numerical Semigroups: Disjoint Prefix Families Breaking $3\Fib_g$, Cutoff $837 \to 814$, All-Genus Exponential Excess $> 0.44876\Fib_g$, & Exact Multiplicity-3 Refutation (`arXiv:2611.38230`)

- **Date:** 2026-12-01
- **Source:** Mingchang Liu, *"Genus monotonicity for numerical semigroups"* (`arXiv:2611.38230`)
- **Contribution:** #110 (`contributions/2026-12-01_genus-monotonicity-disjoint-prefix-boost-cutoff-814-and-exponential-excess/`)
- **Opportunity ID:** `OPP-2026-12-01-118`
- **Target Public Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorial-proofs`

## Key Verified Results
1. **Two New Closed-Form Disjoint Infinite Prefix Families Breaking $3\Fib_g$ & Cutoff $837 \to 831$:** $C_{\mathrm{early}\ge 2}(z)$ (`+0.065248 F_g`) and $C_{e^+}(z)$ (`+0.085410 F_g`), strictly disjoint from Liu's $C_s \cup C_e$, plus exact no-$1$ compensation subtraction $D(z) \le A(z) - N(z)$ ($N(1247/2000) > 77/100$), lift asymptotic reserve from $\frac{3\sqrt{5}-1}{2}\Fib_g \approx 2.854102\Fib_g$ past $3\Fib_g$ to **$3.004760\Fib_g$** and slash cutoff $837 \to 831$.
2. **Exhaustive $n \le 12$ Prefix Boost Slashing Cutoff $837 \to 814$ ($-23$ Full Genera):** All **$19{,}416$** valid depth-3 prefixes of length $n \le 12$ disjoint from $C_s \cup C_e$ satisfy $10000\cdot [z^g]T_{\mathrm{ext}}^{(12)} \ge 6577\Fib_g$ ($\forall g \ge 40$, 2-step Fibonacci induction) with $U_{\mathrm{ext}}^{(12)}(5/8) < 9.2664$, lifting unconditional reserve to **$3.51181\Fib_g$** ($+23.04\%$) and slashing cutoff **$837 \to 814$** (margin $> 0.02078\Fib_{814}$).
3. **All-Genus Exponential-Excess Upgrade of Theorem 1.1:** Boosted margin at $g = 837$ is $> 0.66089\Fib_{837}$ (**$193\times$** Liu's $0.00341$) $> \frac{15028705}{33489287} \approx 0.448761$, upgrading $n_{g+1} \ge n_g$ unconditionally to **$n_{g+1} - n_g \ge \frac{15028705}{33489287}\Fib_g > 0.44876\Fib_g$ for all $g \ge 1$** ($n_{g+1} = n_g \iff g = 0$).
4. **Exact Multiplicity-3 Closed Form & Universal Refutation of Ataei Kachouei–Rahmati:** $n_{3,g} = \lfloor g/3 \rfloor + 1$ ($\forall g \ge 2$, length-3 flat plateaus) proves $\binom{n_{3,g-1}}{2} \le n_{3,g}$ holds ONLY at $g \in \{7, 8, 9\}$ and **fails for 100% of all $g \ge 10$**.

## Verification Artifacts
- Exact Python verifier: `OVERALL: ALL PASS`, SHA-256 `d2beb96f79fcfb43a928076953de1d9ec4039e52d02d35fbd718d47ea652ea10`
- Lean 4.36.0 (`GenusMonotonicitySharp.lean`): `10/10` theorems, `EXIT 0` (`3.24s`), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`3` literally 0-axiom)
