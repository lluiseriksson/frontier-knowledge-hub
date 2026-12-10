# Cavity-Induced Enhancement of Singlet Pairing in the Extended Hubbard Model (`arXiv:2612.09299`)

- **Cycle:** `#3014` | **Contrib:** `#24529` | **Sweep:** `#27250`
- **Opportunity ID:** `OPP-2026-12-10-27155`
- **Domain:** `Strongly Correlated Electrons & Cavity QED (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_cavity_hubbard.py`](./verify_cavity_hubbard.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d466976b28065aec1841cbae73ae78437a5f4f2c2708bcb8d1d654d73a6e3ec7`
- **Lean 4.36.0 Module:** [`CavityHubbardSinglet.lean`](./CavityHubbardSinglet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Schrieffer-Wolff even D^K and odd D^J series positivity eq:DKJ, odd-sector dominance u > u^2/4 for u <= 1, Peierls matrix elements |D_{0m}|^2*exp(u) = u^m/m! eq:SW_Peierls_matrix_element_0m, and negative effective pairing shift.

- Verified 3 exact-Q suites covering cavity Schrieffer-Wolff series weights, chord-distance sin^2(pi*r/L) reflection symmetry, and effective singlet pairing energy sign
- Formalized 20 Init-only Lean 4.36.0 theorems including dj_leads_dk_small_u, effective_pairing_shift_nonpos, and conformal_reflection_sym (ALL_ZERO_BAD)
