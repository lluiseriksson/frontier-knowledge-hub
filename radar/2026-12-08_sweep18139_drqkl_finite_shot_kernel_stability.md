# Sweep #18139 — Radius-Aware Dual Stability & Finite-Shot Nystrom Guarantees for Quantum Kernel SVMs (`arXiv:2612.07891`, Cycle #1467)

- **Date:** 2026-12-08
- **Paper:** *Distributionally Robust Quantum Kernel Learning under Finite-Shot Measurements*, `arXiv:2612.07891` (`cs.LG`)
- **Contribution:** [#16967 — `contributions/2026-12-08_drqkl_finite_shot_kernel_stability/NOTE.md`](../contributions/2026-12-08_drqkl_finite_shot_kernel_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18169` | **Lemma ID:** `LEM-2026-12-08-333316826`
- **Verification:** **CLEAN PASS** — exact Q Nystrom query count, dual norm saturation & E2E finite-shot bound verifier (SHA-256 `b9e1b8049d070c4d962da6f8808fd007779e60fe4c8863a88d57de3530f46024`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Stabilized Nystrom quantum kernel reduces queries from Theta(n^2) to nm - m(m+1)/2 with ideal Bernoulli variance <= 1/(4S).
- Unregularized intercept in Pearson chi^2-DRO SVM forces ||alpha||_2^2 <= C^2 * b_rho with b_rho = min((1+2*rho)/n, 1/2), giving centered Lipschitz constant L_rho^bal <= C^2/(4*lambda_0).
- Landmark projection 0 <= K_gamma <= K_Nys <= K_Q and finite-shot concentration yield tight two-sided certificate -B_shot <= J_hat_rho - V_rho(K_Q) <= eps_opt + L_rho^bal*E_app^ctr + B_shot.
