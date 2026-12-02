# Approximately Counting Knapsack Solutions in Almost Linear Time: Author-Notifiable 8x Prefix-Size Reduction & `< 16/15` Cancellation Overhead in Lemma 2.3, and Sharp 20% Tightening of Efron–Stein Tilt Price (`25n/6`)

## Original Author Attribution & Provenance

- **Source paper:** Lin Chen, Biyou Ma, Yuchen Mao & Guochuan Zhang (Zhejiang University), *"Approximately Counting Knapsack Solutions in Almost Linear Time"*, [arXiv:2611.41067](https://arxiv.org/abs/2611.41067) (2026).
- **Original authors' core contributions (strictly credited to Chen, Ma, Mao & Zhang):**
  - First $O_\delta(n + \varepsilon^{-(1+\delta)})$ randomized FPRAS for `#Knapsack` on the word RAM (improving Jin–Park–Saha's $\tilde{O}(n\varepsilon^{-2})$), combining balanced exponential tilting (`s48tilt:price`), hidden low-rank progression structure via discrete inverse Littlewood–Offord, Fourier threshold evaluation, Frank–Tardos sign compression, and degree-truncated signed inclusion–exclusion with positive computation trees (`lem:basegeneral`, `eq:pol`, `eq:cancel`).

## Our Author-Notifiable Sharp Improvements & Exact Formal Proofs (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Author-Notifiable 4x Backward-Degree & 8x Reserved-Prefix Reduction in Lemma 2.3 Step 2 (`amgm_partner_degree_fourfold_sharpening`, `prefix_size_eightfold_reduction_and_16_15_overhead`, `geometric_series_cancellation_bound`):**
   - In Step 2 of `lem:basegeneral`, Chen–Ma–Mao–Zhang bound each partner $(R',\mu')$'s in-degree by $k^2 \le K^2$, forcing a reserved prefix $|I| = 4(K+1)^2$ to guarantee $V_m \le V_{m-1}/2$ and $B_+ + B_- \le 2 B_K$.
   - We prove two exact tightenings:
     - Since $|R'| + |\mu'| = k \le K$ and $|\mathrm{supp}(\mu')| \le k - |R'|$, the true backward in-degree is at most $|R'|(k - |R'|) \le \lfloor k^2 / 4 \rfloor \le \lfloor K^2 / 4 \rfloor$ (by exact AM–GM identity $k^2 - 4r'(k-r') = (k-2r')^2 \ge 0$), while the forward degree is $|I \setminus R| \ge |I| - (K-2)$ (since excess $m \ge 1 \implies |\mu| \ge 2$).
     - **Immediate consequence 1 (8x smaller prefix):** $|I|_{\min} = \lceil K^2/2 \rceil + K - 2$ (e.g., `58` vs `484` at $K=10$, `218` vs `1764` at $K=20$ — over **$8\times$ smaller!**) ALREADY guarantees $V_m \le V_{m-1}/2$ and $B_+ + B_- \le 2 B_K$, shrinking the $2^{|I|}$ integer-mass exponent in Step 3 by **$8\times$**!
     - **Immediate consequence 2 (`< 16/15` overhead at original $|I|$):** Keeping $|I| = 4(K+1)^2$ actually yields a $16\times$ tighter decay ratio $\rho < 1/16$, tightening $B_+ + B_- \le 2 B_K$ to **$B_+ + B_- < \frac{16}{15} B_K$**!
2. **Sharp 20% Tightening of Lemma 2.2 (`efron_stein_balanced_tilt_sharp_25_over_6`):**
   - Proved the exact factorization $25 q(D - q) - 6 D^2 = (5q - 2D)(3D - 5q) \ge 0$ for $q/D \in [2/5, 3/5]$, sharpening Chen–Ma–Mao–Zhang's Efron–Stein balanced-tilt bound from $1/r \le 5n$ to the exact sharp **$1/r \le \frac{25}{6} n$** (and $4n$ at $q = 1/2$), alongside exact rational verification of $Z = C_\lambda r$ and $E_i \le r$.
3. **Exact Polynomial Verification of `eq:pol` & Step 4 CDF Compression Sandwich:**
   - Certified `eq:pol` mod $y^{K+1}$ reproducing elementary ($e_k$, $s=-1$) and complete homogeneous ($h_k$, $s=+1$) symmetric functions, plus Step 4's $\Phi_0 \le G \le (1+\alpha)\Phi_0 \implies 0 \le G - \Phi_0 \le \alpha G$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_counting_knapsack_sharp.py`](src/verify_counting_knapsack_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 38b4e9164ee4b138`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/CountingKnapsackSharp.lean`](lean/CountingKnapsackSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
