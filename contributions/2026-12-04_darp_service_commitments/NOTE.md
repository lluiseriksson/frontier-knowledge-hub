# Cycle #389 — arXiv:2612.05624: Service Commitments in Dial-a-Ride Problems with Stochastic Demand

- **Authors:** Julian Golak and Arne Schulz (University of Hamburg)
- **Target:** `arXiv:2612.05624` (`math.OC`) — *Service Commitments in Dial-a-Ride Problems with Stochastic Demand*
- **Contribution Directory:** `contributions/2026-12-04_darp_service_commitments/`
- **Verifier:** `verify_darp_service_commitments.py` (pure Python stdlib, **zero floats**, exact `Fraction` realization-tree expected revenue evaluator, event-graph builder & bound propagator, exact Vandermonde `#Knapsack` reduction reconstruction from `Thm. thm:complexity`)
- **Formalization:** `DarpServiceCommitments.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Turing `#P`-Hardness Reduction from `#Knapsack` & Exact Vandermonde Inversion (`Thm. thm:complexity`, `App. A.1`):**
   - Constructed the exact star metric DARP-SC instance $\mathcal{I}_{\mathrm{sc}}(k, p)$ from knapsack weights $b = (b_1, \dots, b_m)$ and threshold $L$ (`\Delta = n(b_{\max}+1) + L + 1`, $w_i = \Delta + b_i$, $C_k = 2k(\Delta+1)+2L-1$), verifying metric triangle inequality, time-window feasibility $C_k > e_{i^-}$, and exact tour characterization $|S|(\Delta+1) + b(S) \le k(\Delta+1) + L$.
   - Verified Eq. `(eq:complexityCases)` ($\mathrm{rev}(x, F) \in \{|F|, k, k-1\}$ for $|F| \le k$) across all $2^m$ subsets $F \subseteq R$.
   - Evaluated exact expected revenue $\mathbb{E}_{F \mid x}[\mathrm{rev}(x, F)]$ at $n+1$ rational acceptance probabilities $p_l = (l+1)/(n+2)$ ($z_l = p_l/(1-p_l) = (l+1)/(n+1-l)$), solved the exact `Fraction` Vandermonde linear system by Gaussian elimination, recovered $\varrho_k$, and verified $N_k(L) = \varrho_k - (k-1)\binom{n}{k}$ and $N(L) = \sum_{k=0}^m N_k(L)$ match exhaustive subset counting identically!
2. **Integer Commitment Optimality Reduction (`Lem. lem:intCommit`, `Thm. thm:SCexact`):**
   - Verified `x_i -> floor(x_i)` preserves every integer schedule feasibility while monotonically expanding acceptance realizations $F(\lfloor x \rfloor, \theta) \supseteq F(x, \theta)$ and maximizing expected revenue over $\prod \mathcal{T}_i$.
3. **Binary Realisation Tree & Exact McCormick Linearisation (`Eq. eq:SC2–eq:SC5`, `Thm. thm:SCexact`):**
   - Verified the $2^{n+1}-1$ binary tree recursion $\pi^k_{H\cup\{k\}} = p_k(x_k)\pi^{k-1}_H$, $\pi^k_H = \pi^{k-1}_H - \pi^k_{H\cup\{k\}}$ and McCormick inequalities `(eq:SC3)` match exact $\prod_{i\in F} p_i(x_i) \prod_{i\notin F} (1-p_i(x_i))$ identically in `Fraction` and sum to `1`.
   - Verified exact subproblem counts in Table `tab:exactsize` (`2^n - 1` nonempty subsets: `15, 31, 63, 255, 1023, 4095` for $n \in \{4,5,6,8,10,12\}$).
4. **Event-Graph Construction, Bound Propagation Pruning & Valid Ride-Time Inequalities (`Sec. 4.1`, `App. A.2–A.3`):**
   - Constructed exact capacity-`Q` sorted-onboard event graph $G=(V,A)$ (`Q=3`), ran iterative `App. A.2` $B_v^{LB} / B_v^{UB}$ propagation pruning and strengthened ride-time lower bounds $\bar{t}_{vw} = \max(t_{v_1 w_1}, B_w^{LB} - B_v^{UB})$, verifying $A$-priori expected revenue matches Eq. `(eq:APobj)` (`sum a_i (1 - s_i (B_{i^-} - e_{i^-}))`) and strictly dominates uniform-detour / forced-100%-service restrictions on multi-request pooling examples.
