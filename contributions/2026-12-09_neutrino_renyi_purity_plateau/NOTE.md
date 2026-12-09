# Angle-locked Rényi entropy plateau in wave-packet decoherence of neutrino oscillations: a population-preserving diagnostic (`arXiv:2612.10765`)

- **Cycle:** `#2436` | **Contrib:** `#20562` | **Sweep:** `#22668`
- **Opportunity ID:** `OPP-2026-12-09-22258`
- **Domain:** `Neutrino Oscillation Wave-Packet Decoherence & Renyi-2 Entropy (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_neutrino_renyi_purity_plateau.py`](./verify_neutrino_renyi_purity_plateau.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=464847e64d3aa94fe0a0a1eb9eb4deb969d6354afaefddcb1cfcf9e46a72e5bf`
- **Lean 4.36.0 Module:** [`lean/NeutrinoRenyiPurityPlateau.lean`](./lean/NeutrinoRenyiPurityPlateau.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact two-state purity enclosure 1/2 <= Tr(rho^2) <= 1, decoherence monotonicity under fixed populations, and angle-locked plateau bounds.

- Verified 3 exact-Q two-state purity enclosure, population-preserving decoherence monotonicity, and PMNS angle-locked plateau checks
- Formalized 20 Init-only Lean 4.36.0 theorems including purity_lower_identity, purity_upper_bound, and purity_decoherence_monotone (ALL_ZERO_BAD)
