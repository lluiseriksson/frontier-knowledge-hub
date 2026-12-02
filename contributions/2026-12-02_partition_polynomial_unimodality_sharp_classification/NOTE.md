# Sweep #312 / Contribution #293 — Complete Strict-Unimodality Classifications, Monotone-Weight Generalization, and Exact Sharpness Thresholds for Partition Polynomials (`arXiv:2612.01900`)

- **Target Paper:** Zhongjie Li, *"Coefficientwise unimodality of partition polynomials via Gaussian binomial expansions"*, `arXiv:2612.01900` (2026-12-02).
- **Opportunity ID:** `OPP-2026-12-02-339`
- **Node:** `msi-knowledge-scout` (`192.168.8.116`)
- **Verification Artifacts:**
  - Exact zero-float verifier: [verify_partition_polynomial_unimodality_sharp.py](src/verify_partition_polynomial_unimodality_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `db70da2a1feed0c67f287755d18e6a956b3d0ad046b7bce69ba3884e6cc3fbdb`)
  - Certificate: [partition_polynomial_unimodality_sharp_cert.json](certificates/partition_polynomial_unimodality_sharp_cert.json)
  - Formal proof: [PartitionPolynomialUnimodalitySharp.lean](lean/PartitionPolynomialUnimodalitySharp.lean) (**20/20 theorems**, Lean 4.36.0 `-DwarningAsError=true`, `LEAN_EXIT=0`, `14.10s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`)

---

## Summary of Original Upgrades Over `arXiv:2612.01900`

Zhongjie Li (`arXiv:2612.01900`) establishes symmetry and coefficientwise (weak) unimodality in $q$ for two parametric partition polynomials — $B_n(q;\beta) = \prod_{k=1}^n (1 + (2+\beta)q^k + q^{2k})$ (Theorem 2.2) and $F_{k,L}(q;\beta) = \sum_{\lambda\in\mathcal{P}_{k,L}} (1+\beta)^{g(\lambda)} q^{|\lambda|}$ (Theorem 3.1) — together with support intervals for fixed-$\beta^r$ slices $H_{n,r}(q)$ (Corollary 2.3) and $G_{k,L,r}(q)$ (Corollary 3.2), plus a Remark noting $H_{n,n-1}(q)$ is not strictly unimodal for $n \ge 2$.

We strictly upgrade **every** main result of `arXiv:2612.01900` with complete all-parameter theorems:

1. **Pure-Pascal Proof of Lemma 2.1 (`chebyshev_V_eq_C_closed_form`):**
   Replaces the formal-power-series argument for $V_j(1 + \beta/2) = C_j(\beta) = \sum_{r=0}^j \binom{j+r}{2r}\beta^r$ by an elementary 2-line Pascal double-recurrence identity $\binom{n+2}{k+2} + \binom{n}{k+2} = 2\binom{n+1}{k+2} + \binom{n}{k}$ valid over $\mathbb{Z}[\beta]$ for all $j \ge 0$.
2. **Strict-Unimodality Upgrade of Theorem 2.2 via Universal Symmetric Chain-Square Theorem (`square_symm_unimodal_strict_step`):**
   For **any** $N \ge 1$ and **any** symmetric unimodal sequence $(a_i)_{i=0}^N$ with $a_0 > 0$, constructive symmetric-chain decomposition $Q(q) = \sum_{t=0}^{\lfloor N/2 \rfloor} c_t S_{t,N-t}(q)$ proves $(Q^2)_m - (Q^2)_{m-1} \ge a_0^2$ for **every** $1 \le m \le N$. Applied to $B_n(q; 0) = Q_n(q)^2$ ($Q_n(q) = \prod_{k=1}^n (1+q^k)$, $a_0 = 1$), this upgrades Theorem 2.2 from weak to **strict unimodality** for all $n \ge 1, b \ge 0$ with universal step bound $b_{n,m}(b) - b_{n,m-1}(b) \ge 1$ (sharp at $m = 1, 2$ for all $n \ge 2$).
3. **Complete All-$(n, r)$ Strict-Unimodality Classification of $H_{n,r}(q)$ (`Hn_r_universal_plateau_bound`):**
   Upgrades Li's single-slice Remark ($r = n-1$) to the complete dichotomy: for all $n \ge 1$ and $0 \le r \le n$,
   $$H_{n,r}(q) \text{ is strictly unimodal on } [s_r, N] \iff r \in \{0, n\}.$$
   For every $1 \le r \le n-1$, $s_r + 1 \le N$ and $s_r + 1 < s_{r+1}$, forcing $[q^{s_r}] H_{n,r}(q) = [q^{s_r+1}] H_{n,r}(q) = 1$.
4. **Sharp Negative-$\beta$ Thresholds for $B_n(q; b)$ (`Bn_peak_diff_exact_factorizations_1_to_5`, `Bn5_negative_on_subinterval_below_sqrt3_minus_2`, `Bn_n1_to_6_strict_unimodal_at_minus_quarter`):**
   - Exact complete factorizations of $b_{n,N}(b) - b_{n,N-1}(b)$ for $n = 1..5$, culminating at $n = 5$ in $(1+b)^2(3+b)(1+4b+b^2)$, proving $b^*(5) = \sqrt{3} - 2 \approx -0.26794919$ is a hard global obstruction: no uniform unimodality bound $b \ge b_0$ can hold below $\sqrt{3} - 2$.
   - Conversely, shifted coefficientwise unimodality of $B_n(q; u - 1/4)$ in $u$ holds with zero failures across $n = 1..14$, and $4^n B_n(q; -1/4) = \prod_{k=1}^n (4 + 7q^k + 4q^{2k})$ is strictly unimodal across $n = 1..50$ (formally certified for $n = 1..6$ in Lean).
5. **General Monotone-Weight Unimodality Theorem (`abel_telescoping_monotone_weight`, `monotone_weight_staircase_unimodal`):**
   Strict generalization of Theorem 3.1 via exact Abel summation: for **any** weight $w : \mathbb{N} \to R$,
   $$F_{k,L}^{(w)}(q) = \sum_{\lambda\in\mathcal{P}_{k,L}} w(g(\lambda)) q^{|\lambda|} = w(0) A_0(q) + \sum_{d=1}^R (w(d) - w(d-1)) A_d(q)$$
   is symmetric about $kL/2$, and (coefficientwise) unimodal whenever $w(0) \ge 0$ and $w$ is nondecreasing (simultaneously unifying Theorem 3.1, Corollary 3.2, moment weights $d^p$, and threshold indicators).
6. **Complete All-$(k, L, r)$ Strict-Unimodality Classification of $G_{k,L,r}(q)$ (`G2_L_r_exact_strict_step`, `Gk_ge3_universal_plateau_bound`):**
   For all $k \ge 2$, $L \ge 1$, $0 \le r \le R = \lfloor L/(k-1) \rfloor$:
   $$G_{k,L,r}(q) \text{ is strictly unimodal on } [r|\delta_k|, \lfloor kL/2 \rfloor] \iff (k = 2 \text{ and } 1 \le r \le L) \;\text{ or }\; (k \ge 3 \text{ and } L = (k-1)r).$$
   For $k = 2, 1 \le r \le L$, the exact step formula gives $[q^m]G_{2,L,r} - [q^{m-1}]G_{2,L,r} = \sum_{r \le d \le m,\, 2 \mid (m-d)} \binom{d-1}{r-1} \ge \binom{m-1}{r-1} \ge 1$. For $k \ge 3$ and $L > (k-1)r$, $r|\delta_k| + 1 \le \lfloor kL/2 \rfloor$ and $r|\delta_k| + 1 < (r+1)|\delta_k|$ force $[q^{r|\delta_k|}] G_{k,L,r} = [q^{r|\delta_k|+1}] G_{k,L,r} = 1$.
7. **Exact Sharpness $b^*(k, L) = 0$ of Theorem 3.1 on Two Infinite Families (`F2_L_sharpness_at_m1_all_L`, `c23_quasipolynomial_3term_sums`, `F3_even_L_sharpness_all_t_all_b_in_neg1_0`):**
   - **Infinite Family I ($k = 2$, all $L \ge 1$):** $f_{2,L,1}(b) - f_{2,L,0}(b) = b$, so $F_{2,L}(q; b)$ is unimodal iff $b \ge 0$ and strictly unimodal iff $b > 0$.
   - **Infinite Family II ($k = 3$, all even $L = 2t \ge 2$):** Using the exact period-6 generating function $c_{2,3}(r) = [q^r](1-q^2)^{-1}(1-q^3)^{-1} = \lfloor r/6 \rfloor + \mathbf{1}_{r \not\equiv 1 \pmod 6}$, we prove for **every** $t \ge 1$ that at $m^*(t) = 3t$ (odd $t$) or $3t - 1$ (even $t$), $a_{0,m^*} - a_{0,m^*-1} = 0$ and $a_{1,m^*} - a_{1,m^*-1} = 1$, forcing $f_{3,2t,m^*}(b) - f_{3,2t,m^*-1}(b) \le b < 0$ for **all** $b \in [-1, 0)$ ($b^*(3, 2t) = 0$).
   - **Sporadic Pak–Panova Plateau Witnesses & Negative Regime:** Exact $b^*(k, L) = 0$ witnesses at $m = D/2$ for $(k, L) \in \{(6,5),(6,7),(6,9),(6,11),(6,13),(7,6),(7,10)\}$, while $F_{k,L}(q; -1) = A_0 - A_1$ remains unimodal across all $k \in \{4, 5, 8, 9\}$, $k - 1 \le L \le 25$.
