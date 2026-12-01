# Radar Sweep #119 — Counterexample to Conjecture C (`arXiv:2611.39807`)

- **Date:** 2026-12-01
- **Source:** Youmbai Riad, *"A counterexample to Conjecture C"* (`arXiv:2611.39807`, `math.GR`) — Conjecture C of IKMM (2006) / Navarro Conjecture 8.1 (2023)
- **Opportunity ID:** `OPP-2026-12-01-141`
- **Contribution #132:** [`contributions/2026-12-01_conjecture_c_minimal_counterexample_and_family/NOTE.md`](../contributions/2026-12-01_conjecture_c_minimal_counterexample_and_family/NOTE.md)
- **Target Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/algebra-formal`

## Summary of Unconditional Contributions
1. **Complete Independent Constructive Verification of `arXiv:2611.39807`:** Audits Riad's explicitly unverified AI-generated counterexample (`|G| ~ 2.40e34`) line by line (confirming Fitting height 2, derived length 3, and full soundness of Claims 1–2) and explicitly constructs $\mathbb{F}_{p^4}$, $B(u,v) = \mathrm{Tr}(\gamma u v^{p^2})$, and order-$5$ irreducible matrices $M_\sigma \in \mathrm{Sp}_4(\mathbb{F}_p)$ for all $6$ odd primes $(3, 7, 13, 17, 23, 37)$.
2. **2,166,998× Sharp Order Reduction via $p = 2$ ($E_1 = 2^{1+4}_-$):** Eliminates Riad's odd-prime restriction using the exact bilinear 2-cocycle $\beta(u, v) = \sum_{0 \le i < j \le 4} u_i v_j \bmod 2$ on the zero-sum hyperplane $W_1 \subset \mathbb{F}_2^5$: cyclic shift $\sigma$ preserves $\beta$ identically with zero coboundary correction, yielding an exact order-$5$ irreducible automorphism of $2^{1+4}_-$ (order 32, certified exhaustively in Lean 4 with 0 axioms). Replacing $p_6 = 37$ by $p_1 = 2$ gives $(2, 3, 7, 13, 17, 23)$ with $|G_{\min}| = 11{,}086{,}309{,}765{,}822{,}174{,}351{,}713{,}554{,}400 \approx 1.11 \times 10^{28}$ (**$(37/2)^5 = 2{,}166{,}998.65\times$ smaller**) and $D_{\min} = 45{,}576{,}272{,}196$ (**$342.25\times$ smaller**).
3. **Exact Global Minimality Theorem ($k \ge 6$):** Proves every group $Q_j$ of order $\le 4$ satisfies $\mathrm{ord}_e(p) \le 2$ (forcing $d_j \le 1$), so $|Q_j| \ge 5$ for all $j$, whence the exact covering union bound $\sum 1/|Q_j| > 1$ forces $k \ge 6$ — proving $A = C_5 \times C_5$ with $(2,3,7,13,17,23)$ is the unique global minimum in the elementary-abelian extraspecial-product architecture.
4. **Infinite Prime-Power Family with Unbounded $p$-Part Gap:** Generalizes to every prime $q \ge 5$ ($A = C_q \times C_q$, $q+1$ primes of order $q-1 \pmod q$) achieving $\chi(1)_{p_j} / |g^G|_{p_j} \ge p_j^{(q-3)/2} \to \infty$, constructively verified at $q = 7$ across all $8$ primes $(3, 5, 17, 19, 31, 47, 59, 61)$ in $\mathrm{Sp}_6(\mathbb{F}_p)$.

## Verification
- **Python (zero-float):** `python -W error contributions/2026-12-01_conjecture_c_minimal_counterexample_and_family/src/verify_conjecture_c_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `1eb075dabb67c24feaafd4ebb2a327330c4cbca873f6a5e52b435b390116b549`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `contributions/2026-12-01_conjecture_c_minimal_counterexample_and_family/lean/ConjectureCSharp.lean` -> `EXIT 0`, `9/9` theorems (`3/9` literally 0-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice`.
