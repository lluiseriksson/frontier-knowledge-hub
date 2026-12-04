# Sweep #5210 — Flow-based Slice Sampling (`arXiv:2612.06030`, Cycle #399)

- **Date:** 2026-12-04
- **Paper:** *Flow-based Slice Sampling*, `arXiv:2612.06030` (`math.PR`)
- **Contribution:** [#5065 — `contributions/2026-12-04_flow_slice_sampling/NOTE.md`](../contributions/2026-12-04_flow_slice_sampling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5235` | **Lemma ID:** `LEM-2026-12-04-333315759`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `c290f1709172e15c87a85496c7a93bec51ea4f5391a962da91d4dd478de5d301`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Prop. joint_slice slab integration recovers posterior marginal pi_0(x)L(x)/Z (Z=37/10) and SNIS weights unbiasedly reweight prior draws to the joint slice law.
Verified exact rational detailed balance pi(x)*P_afb(x,y) = pi(y)*P_afb(y,x) and stationary eigenvector identity under deliberately skewed neural-flow approximations q_u != mu_u.
Verified Theorem thm:bias W_1 ergodicity contraction (tau=5/18 < 1, bias=11/160 <= 9/65), audited SNIS u-averaged loss vs ess_sup_u condition in Lem. kernel_error, and formalized 20 constructive Lean 4.36.0 theorems (0 Classical.choice).
