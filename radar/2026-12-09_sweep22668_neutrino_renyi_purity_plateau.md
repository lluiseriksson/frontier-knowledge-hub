# Sweep #22668 — Angle-locked Rényi entropy plateau in wave-packet decoherence of neutrino oscillations: a population-preserving diagnostic (`arXiv:2612.10765`, Cycle #2436)

- **Date:** 2026-12-09
- **Paper:** *Angle-locked Rényi entropy plateau in wave-packet decoherence of neutrino oscillations: a population-preserving diagnostic*, `arXiv:2612.10765` (`Neutrino Oscillation Wave-Packet Decoherence & Renyi-2 Entropy (hep-ph)`)
- **Contribution:** [#20562 — `contributions/2026-12-09_neutrino_renyi_purity_plateau/NOTE.md`](../contributions/2026-12-09_neutrino_renyi_purity_plateau/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22258` | **Verifier SHA-256:** `464847e64d3aa94fe0a0a1eb9eb4deb969d6354afaefddcb1cfcf9e46a72e5bf`
- **Verification:** **CLEAN PASS** — `python -W error verify_neutrino_renyi_purity_plateau.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeutrinoRenyiPurityPlateau.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q two-state purity enclosure, population-preserving decoherence monotonicity, and PMNS angle-locked plateau checks
- Formalized 20 Init-only Lean 4.36.0 theorems including purity_lower_identity, purity_upper_bound, and purity_decoherence_monotone (ALL_ZERO_BAD)
