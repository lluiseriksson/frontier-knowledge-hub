# An Exponential Lower Bound on the Migration Factor for Online Makespan Scheduling (`arXiv:2612.11324`)

- **Cycle:** `#1853` | **Contrib:** `#18364` | **Domain:** `cs.DS` (Online Algorithms & Scheduling)
- **Paper:** *An Exponential Lower Bound on the Migration Factor for Online Makespan Scheduling*, `arXiv:2612.11324`
- **Python Verifier:** [`verify_migration_factor_makespan_scheduling.py`](./verify_migration_factor_makespan_scheduling.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/MigrationFactorMakespanScheduling.lean`](./lean/MigrationFactorMakespanScheduling.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Exponential Migration Lower Bound (`Thm. main`, `Cor. main`):** On $m = 2^k - 1$ identical machines ($k \ge 2$) and $0 < \varepsilon < \frac{1}{880k + 1}$, every $(1+\varepsilon)$-competitive deterministic online makespan algorithm has migration factor at least $\frac{165}{4} k (2^k - 1) > 2^k$, and for $0 < \varepsilon \le \frac{1}{1762}$, migration exceeds $2^{1/(880\varepsilon) - 2}$, ruling out $\mathrm{poly}(1/\varepsilon)$ migration.
2. **Adversarial Offline Construction (`Thm. offline`):** With reference makespan $T = 880k$, job sizes bounded in $[55k, 715k]$, and a single triggering job $x$ of size $4$, unique optimal schedule separation forces full cascade migration across levels $i = 1, \dots, k$.
3. **3-Free Stanley Sequence Offset Structure (`Lem. num`):** Offset sequence $(\varphi_j)_{j \ge 0} = (0, 1, 3, 4, 6, 7, \dots)$ (base-3 digits restricted to $\{0, 1\}$) obeys $0 = \varphi_0 < \varphi_1 < \dots < \varphi_k \le 3k/2$ and the forbidden-average property $2\varphi_{i+1} - \varphi_i \equiv 2 \pmod 3$.
