# Sweep #18159 — Minimax No-Information Ceiling, Exp/Uniform Floor Gaps & Misspecification Tolerance in Restarts (`arXiv:2612.07517`, Cycle #1487)

- **Date:** 2026-12-08
- **Paper:** *Allocating Restarts Across Instances: Tail Shape and the Value of Knowing the Optimum*, `arXiv:2612.07517` (`math.PR`)
- **Contribution:** [#16987 — `contributions/2026-12-08_restart_allocation_tail_floor/NOTE.md`](../contributions/2026-12-08_restart_allocation_tail_floor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18189` | **Lemma ID:** `LEM-2026-12-08-333316846`
- **Verification:** **CLEAN PASS** — exact Q Karamata stopping ratios, Cauchy-Schwarz split & Uniform/Exp ceiling verifier (SHA-256 `287e5536a7e3413498fdd018f180c98b8392dbdf38489a77b7cfe5cc93121545`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Power-law tails F(x) ~ c x^beta yield exact reservation mean m(t)/t -> beta/(beta+1) and Lagrangian decoupled minimax floor-free value V_U(u) = Phi(u).
- Heterogeneous Exp(1) scales allocate optimal draws u_i proportional to sqrt(a_i) achieving (sum sqrt(a_i))^2/(N^2 u), while Uniform(0,a) gives exact gap V_U/V_K = 4/3 vs Exp factor 2.
- Tail exponent misspecification on lognormal scales retains >= 1 - ((beta'-beta)/(beta*(beta'+1)))^2 >= 0.92 across [0.75, 3] at beta=1.5.
