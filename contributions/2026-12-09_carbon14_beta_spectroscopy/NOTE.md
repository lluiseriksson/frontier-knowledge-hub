# One person's background is another's signal: precision beta-spectroscopy with the 14C events of Borexino and JUNO (`arXiv:2612.10633`)

- **Cycle:** `#2507` | **Contrib:** `#21012` | **Sweep:** `#23183`
- **Opportunity ID:** `OPP-2026-12-09-22709`
- **Domain:** `Neutrino Scintillator 14C Beta-Spectroscopy & Weak Magnetism (hep-ex, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_carbon14_beta_spectroscopy.py`](./verify_carbon14_beta_spectroscopy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=218a58cdd437d2ba4821410dea001f38315543c55bc5569a75d8907547b0d8ae`
- **Lean 4.36.0 Module:** [`lean/Carbon14BetaSpectroscopy.lean`](./lean/Carbon14BetaSpectroscopy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 14C beta endpoint phase factor (Q - T)^2, atomic screening shift E_e - V_0, and linear weak-magnetism shape factor C(E_e) = 1 + a*T.

- Verified 3 exact-Q beta phase-space endpoint, atomic screening energy shift, and spectral shape factor linearity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including screened_le_unscreened, shape_factor_diff_linear, and phase_space_factor_nonneg (ALL_ZERO_BAD)
