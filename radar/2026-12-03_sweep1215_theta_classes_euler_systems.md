# Frontier Radar — Sweep #1215: Theta Classes on Modular Curves and Euler Systems I: Constructions (`arXiv:2612.00677`)

- **Date:** 2026-12-03
- **Paper:** Ashay Burungale & Marco Sangiovanni Vincentelli, *Theta classes on modular curves and Euler systems I: Constructions* ([arXiv:2612.00677](https://arxiv.org/abs/2612.00677), `math.NT`)
- **Contribution:** `#1173` — [`contributions/2026-12-03_theta_classes_euler_systems/NOTE.md`](../contributions/2026-12-03_theta_classes_euler_systems/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1238` | **Ledger ID:** `LEM-2026-12-03-14811`
- **Running Total:** **3,460 / 3,460** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Exact Partial CM Theta Series, Inert Annihilation & $U_p$-Eigenvalues (`T1`–`T9`):** Verified `Eq. (1.1.0.a)` unit injectivity $\mathcal{O}_{\mathcal{K}}^\times \hookrightarrow (\mathcal{O}_{\mathcal{K}}/\mathfrak{p})^\times$ (`Z[i], p=5` & `Z[omega], p=7`, axiom-free `[]`, plus universal odd-$p$ proof), computed exact $q$-expansions up to $q^{120}$ / $q^{90}$ verifying $a_\ell = 0$ on all inert primes, exact $U_5$/$U_7$ eigenvalues, exact Gauss sum $|G|^2 = 5$ in $\mathbb{Q}(\zeta_5)$, and `Lemma A.2.6` Weil root number $|W(\chi)|^2 = 1$.
2. **Exact Siegel-Unit / Kato Eisenstein Identity (`Prop. 2.1.2`, `App. A.1`, `T16`–`T18`):** Verified term-by-term over $\mathbb{Q}(\zeta_N)$ ($N = 3..6$, up to $q^{24/N}$) that $-q \frac{d}{dq} \log g_{\alpha,\beta} = F(\alpha,\beta)$, formalized constant-term symmetry, exact divisor bijection, and $24 \mid (c_\circ^2 - 1)$ for $(c_\circ, 6) = 1$.
3. **Exact `Theorem 1.5.1` Coleman–Voloch Denominator Cancellation (`T10`–`T11`):** Proved universally for odd $p \ge 3$ and $k \in \mathbb{Z}$ that $k(p-1) \ge -(p-2) \implies k \ge 0$ (integrality), while omitting $\varpi$ fails at $k = -1$.
4. **Exact `Theorem 1.5.2` Inertia-Splitting & Exceptional $i = p - 2$ Algebra (`T12`–`T15`, `T19`–`T20`):** Formalized nonexceptional idempotent $e_+ = (a-1)^{-1}(\sigma_0 - I)$, unique exceptional index $i = p - 2$, integral operator $P = a I - \sigma_0$ (`(sigma_0 - I) P = 0` over $\mathbb{Z}[a, c]$), irregular weight-one two-theta lift via $(b_1 - b_2)/\pi$, and `Theorem B` level LCM divisibility.
5. **Verification:** Python `ALL PASS` (`103 ms`, SHA-256 `62cb9d99f1a49de6b5369e503982e09859a9ce48f67cdc048645a147f9c40898`) + Lean 4.36.0 `20/20` (`2.80 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` axiom-free `[]`).
