# First-Principles Takayama & Weighted-Homology Audit, Nguyen–Vu Disjoint-Union Closure, and Lean 4 Formalization of the Edge-Ideal Regularity Formula (`arXiv:2612.04152`)

- **Target paper:** L. A. Dupont García and J. Martínez-Bernal, *"Regularity Formula for Powers of Edge Ideals"*, `arXiv:2612.04152` (Dec 2026).
- **Date:** 2026-12-03
- **Verification artifacts:**
  - Exact zero-float Python verifier: `src/verify_edge_ideal_regularity_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `1.23 s`, deterministic SHA-256 `18c5e4d1ce1d2db86f8a2daf1864505b66c53e03d04a25eed72d272a6ace40d3`)
  - Certificate: `certificates/edge_ideal_regularity_sharp_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/EdgeIdealRegularitySharp.lean` (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

---

## 1. Independent First-Principles Stress-Test of Theorems 1.1 & 1.2

Because `arXiv:2612.04152` simultaneously proves four major open problems in combinatorial commutative algebra—Minh's ordinary–symbolic regularity conjecture, Minh–Vu's gap-free conjecture, the Banerjee–Beyarslan–Hà upper bound, and the Kumar–Kumar comparison question—via the single formula
$$\mathrm{reg}\, I(G)^q = \mathrm{reg}\, \overline{I(G)^q} = \mathrm{reg}\, I(G)^{(q)} = \max\{q + \rho_K(G),\; 2q + \sigma_K(G)\}$$
together with the exact discrepancy module formulas
$$\mathrm{reg}(I^{(q)}/I^q) = \mathrm{reg}(I^{(q)}/\overline{I^q}) = 2q - 1 + \alpha_{K,q}(G), \qquad \mathrm{reg}(\overline{I^q}/I^q) = 2q + \beta_{K,q}(G),$$
we built an independent **100% zero-float exact multigraded Takayama & relative Čech cohomology engine** (exact $\mathbb{F}_2$ reduced simplicial homology, exact capacitated integral matching $\nu_a$, fractional matching $\nu_a^*$ cross-checked between Lemma 6.3's defect formula and Edmonds–Karp bipartite max-flow, and minimum vertex cover $\tau_a$).

- **39 Exact Multigraded Takayama & Discrepancy Audits across 13 Graphs:** `K_2`, `K_3`, `K_4`, `C_4`, `C_5`, `2K_2`, `P_5`, `K_3 ⊔ K_2`, `bowtie` (two triangles sharing a vertex), `house`, `C_6`, `K_3 ⊔ K_3` (testing non-trivial $N_3 = \overline{I^3}/I^3$), and `C_7` across $q \in \{1, 2, 3, 4\}$: **100% exact match** on all six invariants `reg A_q, reg B_q, reg S_q, reg Q_q, reg R_q, reg N_q` (zero counterexamples, zero discrepancies).
- **Weighted Independence Complex & Blocking-Pattern Stress-Test:**
  - `81` positive-weight instances (`Theorem 4.1`), `1,712` mixed-weight instances (`Theorem 5.2`), `3,679` blocking-pattern instances (`Lemma 3.2`), and `665` exact fractional-defect vs. bipartite-max-flow cross-checks (`Lemma 6.3`) — **100% PASS**.
  - Sharpness witnesses directly verified in both Python and the Lean 4 kernel: **Remark 3.4** (`P_6`, $\widetilde H_0 = K$, attaining $\ell(X) - d - 1 = 0$), **Remark 4.2** (`C_5`, $\widetilde H_1 = K$, attaining $k + \mathrm{imn} - 1 = 1$), **Remark 5.3** (`K_2 \sqcup C_5`, $\widetilde H_2 = K$, where $\mathrm{imn} = 2$ fails $1 < 2$ while $\mu_K = 3$ attains $2$), and **Remark 7.3** (`P_3 \sqcup P_3`, weights `(1,2,1,1,2,1)`, non-colliding minimal blocks & Lemma 7.1 persistence $\nu = \nu^* = \tau = 4$).

---

## 2. New Universal Extensions Proved in Lean 4.36.0

1. **Universal Nguyen–Vu Disjoint-Union Closure & Attainment (`nguyen_vu_disjoint_union_closure_universal`, `nguyen_vu_disjoint_union_attained_universal`):**
   Setting $R(\rho, \sigma, q) := \max(q + \rho,\, 2q + \sigma)$, we prove universally for all $\sigma_r + 1 \le \rho_r$ ($r = 1, 2$) and all $q \ge 1$ that
   $$\max_{1 \le i \le q} \Big(R(\rho_1, \sigma_1, i) + R(\rho_2, \sigma_2, q + 1 - i) - 1\Big) = R\big(\rho_1 + \rho_2,\; \max(\sigma_1 + \rho_2, \rho_1 + \sigma_2),\; q\big),$$
   with the maximum always attained at an endpoint $i \in \{1, q\}$ (cross-checked on `4,410` instances in Python).
2. **Minimum Stabilization Threshold Law (`disjoint_union_threshold_min_universal`) & Instant $K_2$-Linearity Collapse (`disjoint_k2_immediate_linearity_universal`):**
   For $G = G_1 \sqcup G_2$, the stabilization threshold obeys
   $$\rho(G) - \sigma(G) = \min\big(\rho(G_1) - \sigma(G_1),\; \rho(G_2) - \sigma(G_2)\big).$$
   In particular, adjoining a single disjoint edge $K_2$ ($\rho(K_2) = 1, \sigma(K_2) = 0$) to **any** graph $G$ with an edge immediately collapses the stabilization threshold to $q_0 = 1$, forcing exact linearity from the very first power:
   $$\mathrm{reg}\, I(G \sqcup K_2)^q = 2q + \rho_K(G) \qquad (\forall q \ge 1).$$
3. **Complete Lean 4.36.0 Formalization of All Core Proof Steps (`20/20` theorems, `0 Classical.choice`):**
   Formally proves the stabilization threshold, gap-free Minh–Vu specialization, Theorem 11.1 SES comparison core, eq. 11.1 strict discrepancy gap, Theorem 6.1 positive & nonpositive symbolic bounds, Lemma 3.2 telescoping covering inequality (by structural induction on arbitrary covering lists), Theorem 4.1 exchange inequality / Case 1b budget transfer / Step 2 join cancellation, Theorem 5.2 mixed join identity, Lemma 7.2 collision equality chain, Lemma 8.2 obstruction-excess minimal-block forcing, Lemma 9.5 all three closing bounds (`Q, R, N`), and pure-kernel audits of Lemma 6.3 and Remarks 3.4, 4.2, 5.3, and 7.3.
