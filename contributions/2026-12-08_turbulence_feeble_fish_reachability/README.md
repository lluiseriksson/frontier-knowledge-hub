# Research Pack: arXiv:2612.10915 (`TurbulenceFeebleFishReachability`)

- **Paper:** `arXiv:2612.10915` (`math.MG`)
- **Title:** When does turbulence strictly help a feeble fish?
- **Authors:** Dmitri Burago
- **Sweep / Cycle:** `SW=19948` / `Cycle #1941` / `OPP-2026-12-08-19978`

## Summary of Exact-Q & Constructive Lean Content
We formalize Dmitri Burago's exact reachability, moving-hyperplane barrier, and periodic flow enhancement inequalities for active swimming in incompressible vector fields (`prop:astar`, `prop:steady-periodic`, `lem:barrier`, `prop:barrier`): the critical swimming-speed inverse coefficient $a_* = \frac{1}{r} \le (1 + \kappa)^{-1}$ ($\kappa > 0$ uniform periodic enhancement), the divergence-free mean-zero boundary flux constraint $\langle |V \cdot n| \rangle \ge c > 0$, the moving-hyperplane barrier invariant $x \cdot e + t \ge b$ under tangent vanishing $V \cdot e = 0$ on $\{x \cdot e = b - t\}$, and the strict enhancement condition $\bar H(P) > |P|$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_turbulence_feeble_fish_reachability.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/TurbulenceFeebleFishReachability.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
