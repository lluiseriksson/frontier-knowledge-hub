# Sweep #6060 — Gas-Filled Anti-Resonant Fibre Optical Parametric Amplifier (`arXiv:2612.05642`, Cycle #430)

- **Date:** 2026-12-05
- **Paper:** *Ultrabroadband optical amplifiers and tuneable ultraviolet generation in gas-filled anti-resonant fibres*, `arXiv:2612.05642` (`physics.optics`)
- **Contribution:** [#5884 — `contributions/2026-12-05_gas_hopa_phase_matching/NOTE.md`](../contributions/2026-12-05_gas_hopa_phase_matching/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6085` | **Lemma ID:** `LEM-2026-12-05-333315790`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `c42d2c58fd3e70977e1fd9f2f016515566fbf9aeb2fd59e93d2cf58d01a70b79`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Proved exact degenerate FWM gas cubic and waveguide hyperbolic dispersion identities cleanly and audited the u^2/3 < 2 (1.928 < 2) and (1 - eps^2)^(-1) > 1 + eps^2 approximations in Eq. rholpm.
Computed zero-float Fraction pressure brackets for 32 um AR-HCFs (6.4-8.1 bar Ar @ 515 nm vs 5.0-6.9 bar measured; 38.6-58.1 bar Kr @ 1030 nm vs 32-46 bar measured), matching Eq. nl Kerr-induced pressure reduction.
Verified Fibre 1 cladding resonance 2*175*sqrt(n^2-1) in [377, 382] nm, all 4 pump-scaling rows (1030/515/343/257 nm) in Table tab:fwm-parameters, and 20 zero-axiom Lean 4.36.0 theorems.
