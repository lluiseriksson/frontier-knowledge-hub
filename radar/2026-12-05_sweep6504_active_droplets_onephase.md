# Sweep #6504 — One-Phase Models for Chemically Active Droplets (`arXiv:2611.35614`, Cycle #472)

- **Date:** 2026-12-05
- **Paper:** *One-phase models for chemically active droplets*, `arXiv:2611.35614` (`math.AP / math-ph`)
- **Contribution:** [#6291 — `contributions/2026-12-05_active_droplets_onephase/NOTE.md`](../contributions/2026-12-05_active_droplets_onephase/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6529` | **Lemma ID:** `LEM-2026-12-05-333315832`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `6044582bfd38a0bacf449f317f670e1afa3cf41569466613910b063411d1cffa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified C^1 polynomial source interpolants G_1..G_4 on quartic psi(r)=(1-r^2)^2 and derived sharp-interface constants alpha, rho_pm, and S_I=(K_+ - K_- + 4/3 L)/sqrt(2) via exact rational integration.
Proved spherical-harmonic dispersion factorization (l-1)(l+d-1), exact l=1 translation cancellation in d in {2,3}, and 60 rational Bessel series sandwich bounds 0 < I_l'/I_l - l/q < q/(2l+d).
Confirmed high-mode -alpha l^3/q^3 stabilization and plus/minus phase S_I sign contrast alongside 20 zero-axiom Lean 4.36.0 theorems.
