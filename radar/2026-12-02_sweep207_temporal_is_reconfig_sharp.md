# Sweep #207 — Temporal Independent Set Reconfiguration (`arXiv:2611.41081`)

- **Date:** `2026-12-02`
- **Opportunity:** `OPP-2026-12-02-231` (Contrib #187)
- **Paper:** Duncan Adamson — *"$k$'s a crowd: Reconfiguring independent sets in temporal graphs"* (`arXiv:2611.41081`, IPL)
- **Status:** Verified (`OVERALL: ALL PASS`, SHA-256 `3286f9e771f9e0f2d2ea16dd55c34365ed75589d5a2a61c3696e15765d111f80`) + Lean 4.36.0 formalized (`14/14` theorems, `0 Classical.choice`, `2.13s`)

## Key Findings & Breakthroughs
1. **Exact Depth-1 Star Dichotomy:** $\mathrm{OPT}(K_{1,m}, T) = m + \mathbf{1}[\bigcup_t E_t = \emptyset]$ (`144` exhaustive stars verified), pinning the sharp depth-1 vs. depth-2 P/NP-c threshold.
2. **Temporal Cycles $C_n$ in Strongly Polynomial Time ($\Delta \le 2$ Complete Tractability):** Refutes `lem:leftWall` on $C_n$ ($n \ge 4, T = n+1$), proves universal-cover walks form a distributive lattice under pointwise $\min/\max$, and gives Tarski-Kleene fixed-point algorithm $Z^{(r+1)} = \max(Z^{(r)}, \mathcal{L}^k(Z^{(r)})-n)$ halting in $\le T(n+T-2)+1$ iterations (`1,992` brute-force cross-checks, `0` mismatches).
3. **Sharp Depth-2 Gadget Tightening:** Exact sharp $L' = n - k + 3$, $R' = (n-k)L' + 2$ cuts both private vertices & lifetime `3.85x` at $k=n/2$ and `14.5x+` at $k=3n/4$.
4. **Snapshot-Reordering Factor-2 Separation:** Permuting the exact same $2m-1$ single-edge snapshots on connected $P_{2m}$ swings $\mathrm{OPT}$ from $2m-1$ to $m$ (ratio $(2m-1)/m \to 2$).

## Artifacts
- `contributions/2026-12-02_temporal_is_reconfig_sharp/NOTE.md`
- `contributions/2026-12-02_temporal_is_reconfig_sharp/src/verify_temporal_is_reconfig_sharp.py`
- `contributions/2026-12-02_temporal_is_reconfig_sharp/certificates/temporal_is_reconfig_sharp_cert.json`
- `contributions/2026-12-02_temporal_is_reconfig_sharp/lean/TemporalISReconfigSharp.lean`
