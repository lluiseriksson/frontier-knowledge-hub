# Sweep #4233 — Universal Constructive Lean 4 Formalization, Suffix-Sharing Strengthening, Lemma 4.6 Parameter Repair & Concrete 2-Stage Execution of the Köthe Conjecture Counterexample (`arXiv:2612.04921`)

- **Date:** 2026-12-04
- **Paper:** Pace P. Nielsen & Manuel L. Reyes, *Understanding the counterexample to Köthe's conjecture*, `arXiv:2612.04921` (`math.RA`)
- **Contribution:** [#4134 — `contributions/2026-12-04_koethe_counterexample_linearization/NOTE.md`](../contributions/2026-12-04_koethe_counterexample_linearization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4256` | **Lemma ID:** `LEM-2026-12-04-333315659`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`135 ms`, SHA-256 `dcfe4dd2d9f8ab367d747bcf0f53a4252c5cbf3be545dd018d9aa6218a90e9f4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4/20` axiom-free).

## Key Contributions
1. **Universal Constructive Ring-Theoretic Core (`T1`–`T3`, `T5`–`T7`, `T15`–`T17`):**
   - Formalized Lam (5.10A), Neumann series inverses, and Remark 2.6 / Theorem 2.5(1) in arbitrary matrix dimension $m + 1$ over an arbitrary `AssocRing R`.
   - Formalized Section 3 weighted left shifts (`BT(R)`, Lemma 3.4(1)-(2), Lemma 3.6 well-supportedness) and Section 5 Corollary 5.2 (nil left/right ideal decomposition $M_2(I) = L_1 + L_2 = R_1 + R_2$, $(1-a)^-1$ factorization, and Amitsur Remark 7 explicit unimodular companion-matrix diagonalization $E_L(I_2 - Ct)E_R = \operatorname{diag}(1, 1 - b't - c't^2)$).
2. **Finding F1 — Lemma 4.6 Parameter Refinement (`c_safe`, lines 1048–1068, `T8`–`T14`):**
   - Naive $c = 1 + D_u + D_v - k$ can become $\le 0$ when $k$ is large (e.g. $k=5, D_u=D_v=1 \implies c=-2$), failing to force $\ell > 0$ from $\ell > c/(d\varepsilon)$; setting $c_{\mathrm{safe}} := 1 + D_u + D_v \ge 1$ and $t \ge c_{\mathrm{safe}}$ guarantees BOTH $\ell = tM > k$ AND $qd \ge \ell + c_{\mathrm{safe}} \ge s$.
   - Certified exact integer Lemma 4.4 criterion ($L(dq_0 - M) > dn$, uniform witness $L_0 = dn + 1$), $d \ge 2$ necessity, Segre dimension bound $\sum d_i + 1 \le \prod(d_i + 1)$, and Lemma 4.7 window $N' = M + N - 1$.
3. **Finding F2 — Strengthening of Suffix-Sharing & Factored Linearizations (`T4`, `T18`):**
   - Proved on Example 2.3 ($g = a + 7b - a^2bcb + 9cab$) that merging duplicate suffix $b$ shrinks $\Lambda_g(z)$ from $7 \times 7$ to $6 \times 6$ with identical $(\Lambda^n)_{11}$ ($n = 1..8$) AND generalized Lemma 2.4(2) prefix-branch factorization ($n = 7, 8$), extending line 604 from Theorem 2.5(1) to full Theorem 2.5(1)–(2).
   - Proved universally in ungraded rings that the $2 \times 2$ factored linearization $\Lambda'_g$ of $g = a(a+b)$ (lines 588–595) satisfies $g^n = 0 \implies (\Lambda')^{2n+1} = 0$.
4. **Concrete 2-Stage Section 4 Execution (`T19`–`T20`):** Certified $M_0 = 1 \mid M_1 = 5 \mid M_2 = 15$ over $\mathbb{Q}^3 \setminus \{0\}$ forcing every length-6 window ($f_1$) and length-17 window ($f_2$) to vanish identically in $M_3(\mathbb{Z}[z])$.
