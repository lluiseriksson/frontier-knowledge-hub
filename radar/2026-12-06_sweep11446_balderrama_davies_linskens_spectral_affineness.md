# Sweep #11446 — 0-Affineness and Reconstruction in Complex-Periodic Spectral Algebraic Geometry (`arXiv:2510.26711`, Cycle #1004)

- **Date:** 2026-12-06
- **Paper:** *Affineness and reconstruction in complex-periodic geometry*, `arXiv:2510.26711` (`Spectral Algebraic Geometry, Chromatic Homotopy Theory & Moduli Stacks`)
- **Contribution:** [#10784 — `contributions/2026-12-06_balderrama_davies_linskens_spectral_affineness/NOTE.md`](../contributions/2026-12-06_balderrama_davies_linskens_spectral_affineness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11476` | **Lemma ID:** `LEM-2026-12-06-333316363`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_balderrama_davies_linskens_spectral_affineness.py`, `-W error`, 50 checks) + Lean 4.36.0 (`BalderramaDaviesLinskensSpectralAffineness.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0d931c82db71660da8b5b1f1e4d1103fd07000ac6595956cda149869b9653109`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Generalized 0-Affineness Theorems (Theorems A-B): proves QCoh(X) ~ Mod_{Gamma(O_X)} for bounded-height complex-periodic stacks and MU-nilpotent periodifications M_{ko}^{or}, M_{tmf}^{or}.
- Spectral Stack Reconstruction (Theorems C-D): establishes Ga : Stk^{aff}_{/M_{FG<=h}^{or}} ~ CAlg(Sp_h)^{op} and reconstructs M_{Ell}^{or} from TMF and M_{Tori}^{or} from KO.
