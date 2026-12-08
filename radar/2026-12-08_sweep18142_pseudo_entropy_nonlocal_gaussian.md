# Sweep #18142 — Complementarity, Similarity Invariance & Transition Correlators in Non-Local Gaussian Pseudo-Entropy (`arXiv:2612.07740`, Cycle #1470)

- **Date:** 2026-12-08
- **Paper:** *Pseudo-Entropy in Non-Local Gaussian Quantum Systems: Quench Dynamics, Renyi Measures, and Thermofield-Double States*, `arXiv:2612.07740` (`quant-ph`)
- **Contribution:** [#16970 — `contributions/2026-12-08_pseudo_entropy_nonlocal_gaussian/NOTE.md`](../contributions/2026-12-08_pseudo_entropy_nonlocal_gaussian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18172` | **Lemma ID:** `LEM-2026-12-08-333316829`
- **Verification:** **CLEAN PASS** — exact Q[i] Gaussian Renyi traces, Schur correlators & similarity invariance verifier (SHA-256 `bb4b73a1052713778717274f4070eed021bb6b0bd8037ae612d1a56d3fcd89e7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Complementarity tau_X ~ tau_{bar X} enforces S^(n)(X)=S^(n)(bar X) and complete-tripartition I_3^(n) = 0, with branch-independent Re S^(2), Re S^(3) in terms of Gamma_X^2.
- Similarity factorization tau^{1|2} = S bar_rho S^{-1} proves block spectra depend on W_1 - W_2 solely through cross-block Delta_{AB} at fixed Wbar.
- Exact transition correlators X = 1/2 Wbar^{-1}, P = 1/2 Wbar - 1/8 Delta Wbar^{-1} Delta, R = i/4 Wbar^{-1} Delta yield exact chi_F/N = 1/16 (w=1) and 3/16 (w=2).
