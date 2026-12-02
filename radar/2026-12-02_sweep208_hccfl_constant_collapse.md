# Sweep #208 — H-CCFL Approximation Constant Collapse (`arXiv:2611.40341`)

- **Date:** `2026-12-02`
- **Opportunity:** `OPP-2026-12-02-232` (Contrib #188)
- **Paper:** Jingyang Zhao & Mingyu Xiao — *"A Constant-Factor Approximation for Capacitated-Cable Facility Location with Hard Facility Capacities"* (`arXiv:2611.40341`)
- **Status:** Verified (`OVERALL: ALL PASS`, SHA-256 `5fab090baf05ee648ccff9bb0c6bb1307b18f12e295dbe1f9ed1ac07aa5f4d0d`) + Lean 4.36.0 formalized (`12/12` theorems, `5/12` 0-axiom, `0 Classical.choice`, `2.19s`)

## Key Findings & Breakthroughs
1. **Bottom-Up Edge-Disjoint Tree Clustering Lemma:** Replaces Euler tour in `clm:transport-feasible` with edge-disjoint connected subtrees ($\sum c(\T_S) \le \Omega^0 + \tau$, verified on `630` trees / `4,351` clusters).
2. **Decoupled $(\lambda = 23/2, \sigma = 23/19)$ CFL Scaling + Single-Cable `4L` Delivery + Metric Scaling $s = 4\sigma$:** Cuts `lem:large` `5L -> 4L`, opening cost coeff `720 -> 43.58`, and $u_t$ scaling `2 -> 23/19`.
3. **Weighted Budget + $(1+\varepsilon)$ Search + Quota-Tree $(2+\varepsilon)$:** Unconditionally collapses local `lem:local` from `15,198*Phi + 30,366*C + 7,932*c(T)` to **`51.72*Phi + 2,613.87*C + 1,013.09*c(T)`** and global $\Gamma$ from **`2^33 = 8,589,934,592`** to **`< 21,218,991`** (**`404.82x` collapse**; limit `< 21,164,628`, `405.86x`), slashing ARP/MDSDVRP/H-CLR by **`404.82x`** with zero new external black boxes.

## Artifacts
- `contributions/2026-12-02_hccfl_constant_collapse/NOTE.md`
- `contributions/2026-12-02_hccfl_constant_collapse/src/verify_hccfl_constant_collapse.py`
- `contributions/2026-12-02_hccfl_constant_collapse/certificates/hccfl_constant_collapse_cert.json`
- `contributions/2026-12-02_hccfl_constant_collapse/lean/HccflConstantCollapse.lean`
