# Radar Sweep #132 — Turán Densities of Daisies (`arXiv:2611.38695`)

- **Date:** 2026-12-01
- **Source:** Ziyi Feng, *"An improved asymptotic lower bound for the Turán densities of daisies"* (`arXiv:2611.38695`, `math.CO`)
- **Opportunity ID:** `OPP-2026-12-01-154`
- **Contribution:** [`contributions/2026-12-01_daisy_turan_sharp_fourier_and_projective/NOTE.md`](../contributions/2026-12-01_daisy_turan_sharp_fourier_and_projective/NOTE.md)
- **Status:** **PROVED, VERIFIED & FORMALIZED** (exact zero-float Python `OVERALL: ALL PASS`, SHA-256 `9a5947ebb5abd0933c8cceabda602645999b6a3a9870814be3ea114b349e12ff`; Lean 4.36.0 `6/6` theorems, `1/6` 0-axiom, `1/6` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2.29s` — **338/338 unbroken streak!**)

## Key Unconditional Sharpenings & Resolutions

1. **Zero-Subtracted Fourier Bound $|A|^4 \le (q-|A|)^3$ (Eliminating Cauchy–Davenport & Kneser Completely):** Subtracting $a=0$ and $t=0$ in `Lemma 4.2` slashes the asymptotic threshold from $q \ge 49$ down to **$q \ge 12$** (`19^4 \cdot 12 > 31^3 \cdot 50`), strictly beats Feng's Kneser bounds at $q=16$ (`|A| <= 5` vs `6` — literally exact via $H_5 \le \F_{16}^\times$) and $q=25$ (`|A| <= 8` vs `9`), and eliminates BOTH Cauchy–Davenport and Kneser from `Theorem 1.4` and `Proposition 5.1`.
2. **Complete Exact Finite-Dimension Classification of $M_r$ (`Remark 1.5`):** Proves $M_r = p_r(2, \{1\})$ uniquely for $r \in \{2, 3, 4\}$ and $M_r = p_r(5, \{\pm 1\})$ uniquely for **ALL $r \ge 5$**, tightening `Remark 1.5`'s error from $(r+1)2^{-r}$ to $\frac{1}{2}(r + \frac{1}{4}) 5^{-r}$ (`> 20,469×` sharper at $r = 10$!).
3. **Asymmetric Two-Level $C_6$-Free Optimality (`Proposition 5.1`):** Proves $M^2 \le (q - \max(|A_1|, |A_2|))^3$ for arbitrary distinct sign-symmetric filters $(A_1, A_2)$ (`M = |A_1||A_2|`): even though asymmetric filtering doubles $M$ at $p=11$ (`8` vs `4`), $\beta_5/5$ remains the unique global maximum across ALL asymmetric pairs!
4. **Exact All-Dimension Projective Sampling Identity (`Section 6.1` Open Question):** Proves via a 5-line missing-row scaling bijection that uniform sampling on $\mathbb{P}^{r-1}(\F_q)$ satisfies $P_r(q, A; \mu_{\mathrm{proj}}) = p_r(q, A) + (1 - |A|/(q-1)) \frac{r! (q-1)^r q^{\binom{r}{2}}}{(q^r-1)^r} > p_r(q, A)$ for **every** $r \ge 2$ (`12000/29791 > 375/961` at $q=5, r=3$), extending Feng's $r=2$ disproof of Alon's uniform-optimality analogue to all $r \ge 2$ while showing projective excess decays super-exponentially.
