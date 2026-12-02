# Knowledge Radar — Sweep #312 (`2026-12-02`)

- **Paper:** Zhongjie Li, *"Coefficientwise unimodality of partition polynomials via Gaussian binomial expansions"* (`arXiv:2612.01900`)
- **Contribution:** `#293` (`contributions/2026-12-02_partition_polynomial_unimodality_sharp_classification/`)
- **Opportunity ID:** `OPP-2026-12-02-339`
- **Status:** Verified (Zero-float Python `OVERALL: ALL PASS`, SHA-256 `db70da2a1feed0c67f287755d18e6a956b3d0ad046b7bce69ba3884e6cc3fbdb`; Lean 4.36.0 `20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Upgrades
1. **Strict-Unimodality Upgrade of Theorem 2.2 ($B_n(q; b)$):** Universal Symmetric Chain-Square Theorem proves $(Q^2)_m - (Q^2)_{m-1} \ge a_0^2$ for every symmetric unimodal $Q$ of degree $N$ with $a_0 > 0$; applied to $B_n(q; 0) = Q_n(q)^2$, upgrades $B_n(q; b)$ to **strict unimodality** ($\ge 1$ step everywhere) for all $n \ge 1, b \ge 0$.
2. **Complete Strict-Unimodality Classifications:**
   - $H_{n,r}(q)$ is strictly unimodal on $[s_r, N]$ iff $r \in \{0, n\}$ (universal plateau $[q^{s_r}] = [q^{s_r+1}] = 1$ for all $1 \le r \le n-1$, upgrading Li's single-slice Remark).
   - $G_{k,L,r}(q)$ is strictly unimodal on $[r|\delta_k|, \lfloor kL/2 \rfloor]$ iff $(k = 2 \text{ and } 1 \le r \le L)$ or $(k \ge 3 \text{ and } L = (k-1)r)$ (exact step $\ge \binom{m-1}{r-1} \ge 1$ for $k = 2$; universal plateau for $k \ge 3$).
3. **Sharpness of $b \ge 0$ Thresholds:**
   - For $B_n(q; b)$: exact peak-difference factorizations for $n = 1..5$ prove $b^*(5) = \sqrt{3} - 2 \approx -0.267949$ via $(1+b)^2(3+b)(1+4b+b^2)$, while $B_n(q; u - 1/4)$ is coefficientwise unimodal in $u$ for $n = 1..14$ and $4^n B_n(q; -1/4)$ is strictly unimodal for $n = 1..50$.
   - For $F_{k,L}(q; b)$: exact sharpness $b^*(k, L) = 0$ proved across **two infinite families** — $k = 2$, all $L \ge 1$ ($f_{2,L,1}(b) - f_{2,L,0}(b) = b$) and $k = 3$, all even $L = 2t \ge 2$ (via period-6 $c_{2,3}$ identities at $m^* = 3t$ / $3t-1$, failing for all $b \in [-1, 0)$) — plus sporadic Pak–Panova witnesses at $k = 6, 7$.
4. **General Monotone-Weight Theorem:** Abel summation strictly generalizes Theorem 3.1 from $(1+\beta)^{g(\lambda)}$ to every nondecreasing weight $w(g(\lambda))$ with $w(0) \ge 0$.
