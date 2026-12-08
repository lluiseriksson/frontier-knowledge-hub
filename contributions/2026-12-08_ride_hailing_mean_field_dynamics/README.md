# Research Pack: arXiv:2612.10945 (`RideHailingMeanFieldDynamics`)

- **Paper:** `arXiv:2612.10945` (`cs.GT`)
- **Title:** Myopic Best-Response Dynamics in Ride-Hailing Mean-Field Games: Convergence, Multiplicity, and Periodicity
- **Authors:** Yunpeng Li, Mingjie Wang, Costas Courcoubetis
- **Sweep / Cycle:** `SW=19945` / `Cycle #1938` / `OPP-2026-12-08-19975`

## Summary of Exact-Q & Constructive Lean Content
We formalize the finite-state simplex invariance, branch-value characterization, and Filippov convex-hull equilibrium structure of myopic best-response dynamics in ride-hailing mean-field games: probability simplex conservation $\mathbf{d} \in \Delta^{N-1}$ ($\sum_k d_k = 1, d_k \ge 0$), essential-branch argmax characterization $k \in K(\mathbf{d}) \iff V_k^{(k)}(\mathbf{d}) = \max_\ell V_\ell^{(k)}(\mathbf{d})$ (`lem:branch-characterization`), zero-sum tangent invariance of Filippov convex combinations $\widehat{\mathcal{F}}(\mathbf{d}) = \mathrm{co}\{F^{(k)}(\mathbf{d})\}$ (`prop:tie-broken-filippov-representation`), and discrete 3-hub open-tie periodic cycle invariants (`prop:open-tie-cycle`) in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_ride_hailing_mean_field_dynamics.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/RideHailingMeanFieldDynamics.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
