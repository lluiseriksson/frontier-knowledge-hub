# Symbolic Dynamics, Distribution-Free Baseline Evaluation & Quantitative Audit of Special Anchor Gram Intervals (`arXiv:2612.01871`)

- **Target paper:** Kirill V. Kapitonets, *Statistics of Riemann Zeta Zeros on Special Anchor Gram Intervals*, `arXiv:2612.01871` (`math.NT`).
- **Date:** 2026-12-03
- **Running total:** **3,240 / 3,240** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Executive Summary & Original Mathematical Contributions

Kapitonets studies the four-state symbolic dynamics $A_1, A_2, A_3, A_4$ of consecutive normalized Riemann zeta zero deviations $(X_k, Y_k)$ relative to anchor points $\bar{t}_k$ ($\theta(\bar{t}_k) = (k - \tfrac{3}{2})\pi$) over the first $2.1 \times 10^6$ zeros, proving empirical frequency symmetries ($\pi_1 = \pi_4$, $\pi_2 = \pi_3$), sign-correlation scaling, and $\ell \sim \sqrt{\tfrac{1}{2}\log\log N}$.

We audit all combinatorial, probabilistic, Markovian, and empirical-regression formulas zero-float over $\mathbb{Z}/\mathbb{Q}$ and formalize **20 theorems** in Lean 4.36.0 (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`), delivering four sharp structural results:

1. **Unconditional 2-Bit De Bruijn Automaton & Exact Telescoping Conservation Law (`Theorems 1–6`):**
   - Identifying $s_k = \mathbf{1}_{\gamma_k > \bar{t}_k} \in \{0, 1\}$, the four states are literally the 2-bit sliding window $(s_k, s_{k+1})$: $A_1=(1,0)$, $A_2=(0,0)$, $A_3=(1,1)$, $A_4=(0,1)$.
   - This proves **unconditionally for every binary sequence** (verified exhaustively on all `32,764` sequences of length $2..14$, `360,456` transitions) that:
     - the regular grammar $A_4(A_3^*)A_1(A_2^*)A_4$ holds with exact 8 allowed / 8 forbidden edges (`Theorems 1–2`),
     - the exact telescoping conservation law $\#A_4 - \#A_1 = s_{\text{end}} - s_{\text{start}} \in \{-1, 0, +1\}$ holds (`Theorems 3–4`),
     - the sign correlation satisfies $\sum \operatorname{sign}(u_k)\operatorname{sign}(u_{k+1}) = (\#A_2 + \#A_3) - (\#A_1 + \#A_4) = N - 2(\#A_1 + \#A_4)$ identically (`Theorem 5`).

2. **NEW Distribution-Free Closed-Form Solution of Section 3's Baseline Model & Centering-Mismatch Diagnosis (`Theorems 8–11`):**
   - Substituting $u = F(x)$ into Kapitonets's Section 3 integrals yields **distribution-free exact polynomials** in the single tail probability $p = F(-1/2) \in [0, 1/2]$ (`Theorems 8–9`):
     $$\pi_1 = (1 - 2p)^2, \qquad \pi_2 = \pi_3 = 2p - 3p^2, \qquad \pi_4 = 2p^2, \qquad \sum_{i=1}^4 \pi_i = 1.$$
   - Hence $\pi_1 = \pi_4$ holds at the **unique** value $p^* = 1 - 1/\sqrt{2} \in (0.29289, 0.29290)$, giving $\pi_1(p^*) = \pi_4(p^*) = 3 - 2\sqrt{2} < 1/4$ (`Theorem 10`, certified via $11^2 = 121 < 128 = 8\cdot 4^2$).
   - **Centering-Mismatch Finding (`Theorem 11`):** Since $\bar{q}_k$ has mean $0$ (`Lemma 2`), $X_k = \bar{q}_k - 1/2$ has mean $-1/2$ and $Y_k = \bar{q}_{k+1} + 1/2$ has mean $+1/2$ (not $0$ as assumed in Sec. 3!). For genuinely centered i.i.d. $U, V \sim \mathrm{Uniform}[-a, a]$ ($a \ge 1$) with $D = \{V \ge U - 1\}$, we prove $P(D) = 1 - (2a-1)^2/(8a^2) > 1/2$ and $\pi_1 = 1/(4a^2+4a-1) < 2a^2/(4a^2+4a-1) = \pi_4$ **strictly for every $a \ge 1$**!

3. **NEW Asymmetric 4-State Automaton Stationary Distribution Theorem (`Theorems 14–15`):**
   - For ANY 4-state De Bruijn Markov chain with arbitrary reversal rates $q_+, q_- \in (0, 1]$, the exact stationary vector $\pi = \frac{1}{q_+ + q_-}(q_+ q_-,\, q_+(1-q_-),\, q_-(1-q_+),\, q_+ q_-)$ satisfies $\pi_1 = \pi_4$ **unconditionally**, whereas $\pi_2 = \pi_3 \iff q_+ = q_-$ (`Theorem 14`, verified over `81` rational $(q_+, q_-)$ pairs).

4. **Exact Rational Audit of Empirical Regressions, Table 1 & Korolev Appendix A (`Theorems 16–20`):**
   - **Sec. 3 Algebraic-Elimination vs. OLS Catch (`Theorem 16`):** Eliminating $\ln x$ between $\sigma^2(x) = 0.00226\ln x + 0.08145$ and $r(x) = 0.0833 + 0.00737\ln x$ gives exact slope $\frac{737}{226} \approx 3.26106$ (not `3.21`) and intercept $\approx -0.18231$ (not `-0.176`); the paper printed the direct OLS coefficients inside the algebraic elimination identity. Also at $\pi_1 = 0.213$, $r = 1 - 4\cdot 0.213 = 0.148$ (printed `0.147`) and $\lambda = \frac{287}{213} \approx 1.3474$.
   - Certified all `9` Table 1 rows (`|r - (1 - 2q)| <= 0.0002`, `|L - 2/q| <= 0.01`, `Theorem 17`) and Korolev's Appendix A double-factorial recurrence $\varkappa(2k) = (2k)!/k!$, $B = A^2 e^{-8} = e^{34}\varepsilon^{-3}$ (`Theorems 18–19`).

## Verification Summary

| Component | Command / Tool | Result | Metrics / Fingerprint |
|---|---|---|---|
| Pure-Python Zero-Float Verifier | `python -W error src/verify_anchor_gram_symbolic_dynamics_audit.py` | **ALL PASS** (`PY_EXIT=0`) | `306 ms`, `32,764` seqs, `360,456` trans, `167` poly, `20` centered, `81` Markov, `9` rows, `24` $\varkappa(2k)$, SHA-256 `c544667cfe7d23795d56d0009a91d9006a1cc7e1822707ec8b2e812790415fa2` |
| Lean 4.36.0 Formal Proof | `lean -DwarningAsError=true lean/AnchorGramSymbolicDynamicsAudit.lean` | **20/20 PASS** (`LEAN_EXIT=0`) | `2.10 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]` |

## Files

- Verifier: `src/verify_anchor_gram_symbolic_dynamics_audit.py`
- Certificate: `certificates/anchor_gram_symbolic_dynamics_audit_cert.json`
- Lean 4.36.0 Proof: `lean/AnchorGramSymbolicDynamicsAudit.lean`
