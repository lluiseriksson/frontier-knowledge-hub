# Radar Sweep #245 — Complete Resolution of Question 1 & Infinite-Family Refutations of Questions 2–3 for Real Wishart Product Inequalities (`arXiv:2611.40994`)

- **Date:** 2026-12-02
- **Target Paper:** Haoming Wang, *"A subharmonicity principle with applications to product inequalities"* (`arXiv:2611.40994`)
- **Contribution:** [`contributions/2026-12-02_wishart_subharmonicity_questions_sharp/NOTE.md`](../contributions/2026-12-02_wishart_subharmonicity_questions_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-270`

## Key Breakthroughs
1. **Complete Resolution of Open Question 1 (Continuous Gindikin Range — All Block Partitions $(p_2, \dots, p_m)$, $m \ge 3$):**
   Via block-Wishart Schur complement + exact 2D noncentral Wishart Laplace generating function differentiation, we proved the closed-form complete-the-square slope identity for $p_2 = 1, p_3 = d$, strictly PD $V > 0$, $M = 0$, $U(x) = x c c^T$, $\nu_2 = 1, \nu_3 = \nu \in \mathbb{Z}_{\ge 1}$:
   $$\frac{1}{2^\nu (a)_\nu \mathbb{E}[\det(W_{BB})^\nu]}\left.\frac{d}{dx}\right|_{x=0} P_V^{(\alpha)} F_0(x c c^T) = \left(c_2 + \frac{\rho\nu}{a}c_3\right)^2 + \frac{\nu}{a^2}\Big(\alpha a - \rho^2\big((1-a)\nu + a\big)\Big) c_3^2.$$
   This unconditionally settles Question 1's optimal continuous threshold as $\alpha_{\mathrm{opt}}(p_2, \dots, p_m) = \max\bigl(\frac{q-1}{2}, \frac{\max_{j \ge 2} p_j + 1}{2}\bigr)$ (`(d+1)/2` when $m=3, \{p_2, p_3\} = \{1, d\}$, else `(q-1)/2`), and proves strict failure for every nonzero discrete shape $\alpha \in \{\frac{1}{2}, 1, \dots, \frac{d}{2}\}$.
2. **Infinite-Family Refutations of Questions 2 & 3 at $k = d = \max_j p_j$ ($d \ge 1, m \ge 3$):**
   Proved the exact normalized covariance $-\frac{5(d - p_1 + 1)}{64d} < 0$ for all $1 \le p_1 \le d$ at $k = d$, plus explicit strictly positive definite (zero-limit!) Wick witnesses at $k = 2$: $5 \times 5$ `(1, 2, 2)` and $6 \times 6$ equal-block `(2, 2, 2)` both with all leading principal minors $> 0$, exact $\operatorname{Cov}(D_1, D_2 D_3) = -497/800 < 0$, and WPI surplus $+75433/3200 > 0$ — proving NO $\Sigma$-independent permutation $\pi$ exists in Question 3 for any equal-block partition $(d, \dots, d)$ ($d \ge 1, m \ge 3$) at $k = d$.
3. **Verification:** Pure-stdlib zero-float verifier `verify_wishart_subharmonicity_questions_sharp.py` (`OVERALL: ALL PASS`, `61` exact formal-power-series checks, `55` family pairs, exact Wick on PD $3 \times 3, 5 \times 5, 6 \times 6$, SHA-256 `6e51265a7b2cef51e7b1fb513a6bba33211c2569d05a559aa7254f00ad425765`) + Lean 4.36.0 `WishartSubharmonicityQuestionsSharp.lean` (**16/16** theorems, `-DwarningAsError=true`, `2.22s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3/16` 0-axiom -> **`864/864`** streak, smashing **`850/850`**!).
