# Scalar Contributions and Angular Asymmetries in D+ -> K- pi+ l+ nu_l Decays (`arXiv:2612.09316`)

- **Cycle:** `#3009` | **Contrib:** `#24524` | **Sweep:** `#27245`
- **Opportunity ID:** `OPP-2026-12-10-27150`
- **Domain:** `High Energy Physics Phenomenology (hep-ph; hep-ex)`
- **Python Verifier (`-W error`):** [`verify_semileptonic_dkpi.py`](./verify_semileptonic_dkpi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=15ef80699959df7297fb6f3442c4ab606faee3cad2e7ad98e47d18d5183e51e9`
- **Lean 4.36.0 Module:** [`SemileptonicDKpiAsymmetries.lean`](./SemileptonicDKpiAsymmetries.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Kallen triangle threshold factorization lambda(M^2, m1^2, m2^2) = (M^2-(m1+m2)^2)*(M^2-(m1-m2)^2) >= 0 eq:momentum, decay partial-rate positivity eq:decay, and scalar Ward identity + q^2=0 pole cancellation eq:scalar-WI.

- Verified 3 exact-Q suites covering 4-body decay threshold Kallen positivity, helicity rate positivity, and q^2=0 form-factor regularity
- Formalized 20 Init-only Lean 4.36.0 theorems including kallen_threshold_factorization, kallen_nonneg_above_threshold, and scalar_wi_pos (ALL_ZERO_BAD)
