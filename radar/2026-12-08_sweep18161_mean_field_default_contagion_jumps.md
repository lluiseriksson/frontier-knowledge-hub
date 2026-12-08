# Sweep #18161 — Heavy-Tail Moment Edge (a > 4), Critical Default Scaling Trichotomy & Contagion Pushforward (`arXiv:2612.07323`, Cycle #1489)

- **Date:** 2026-12-08
- **Paper:** *A mean-field model of default contagion: common jumps from independent shocks*, `arXiv:2612.07323` (`math.PR`)
- **Contribution:** [#16989 — `contributions/2026-12-08_mean_field_default_contagion_jumps/NOTE.md`](../contributions/2026-12-08_mean_field_default_contagion_jumps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18191` | **Lemma ID:** `LEM-2026-12-08-333316848`
- **Verification:** **CLEAN PASS** — exact Q Pareto-edge integration, kappa_N trichotomy & pushforward contraction verifier (SHA-256 `c4d46b91115ac032d8939689ce866cdadfd559e7ade9d7f6476de7ca731f11f5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact integration of symmetric Pareto density g_a(x) for even a > 4 proves unit mass, zero mean, unit variance, fourth moment (a-2)^2/(a(a-4)), and exact tail c^{-a} scaling.
- Aggregate rare-event rate kappa_N = (N/Delta_N) p_N* sharply bifurcates limits into continuous SPDE (kappa_N->0), emergent Poisson jump SPDE (kappa_N->kappa), and systemic collapse (kappa_N->inf).
- Heterogeneous default pushforward T(x,u) = ((1-u)x,u) maintains strict equity survival >= eps*x while rho^2 = s0^2/(s0^2+s1^2) partitions variance exactly.
