# Threshold structure and angular distribution of psi(3686) -> J/psi pi^0 pi^0 in the chiral unitary approach (`arXiv:2612.09635`)

- **Cycle:** `#2875` | **Contrib:** `#23640` | **Sweep:** `#26221`
- **Opportunity ID:** `OPP-2026-12-10-26126`
- **Domain:** `Hadron Physics & Chiral Unitary Theory, Charmonium Decays (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_psi3686_chiral_weights.py`](./verify_psi3686_chiral_weights.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3239054bc5be1d17dc3a5564f5883635592533d06e59a0bf7c0ea8c28849213c`
- **Lean 4.36.0 Module:** [`Psi3686ChiralWeights.lean`](./Psi3686ChiralWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SU(4)/SU(3) trace cancellations in Tr(P^2) and [Tr(P)]^2 = (1/3)*eta^2, coupled-channel squared weights (32 total, 1/9 source ratio), and Kallen lambda = s*(s - 4*m^2).

- Verified 3 exact-Q suites covering neutral-channel meson production traces, Weinberg-Tomozawa kernel ratios, and exact Kallen threshold factorizations
- Formalized 20 Init-only Lean 4.36.0 theorems including neutral_trace_p_sq_diag, kallen_equal_mass_identity, and kallen_above_threshold_pos (ALL_ZERO_BAD)
