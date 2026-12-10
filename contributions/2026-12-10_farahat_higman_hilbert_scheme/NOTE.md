# Differential operators for the graded Farahat--Higman algebra and the Hilbert scheme of the plane (`arXiv:2612.09716`)

- **Cycle:** `#2843` | **Contrib:** `#23233` | **Sweep:** `#25744`
- **Opportunity ID:** `OPP-2026-12-10-25649`
- **Domain:** `Algebraic Combinatorics & Hilbert Schemes, Graded Farahat-Higman Algebra (math.CO)`
- **Python Verifier (`-W error`):** [`verify_farahat_higman.py`](./verify_farahat_higman.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=57aecfc44cfa8b8bb6a80c91da7bf29ff0025a67ea648cc17929503a19ef7c33`
- **Lean 4.36.0 Module:** [`FarahatHigmanHilbert.lean`](./FarahatHigmanHilbert.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Robinson-Schensted Plancherel sum_{lambda |- n} (f^lambda)^2 = n! (n=1..6), Schur star_n/times_n ratio n!, exact Catalan-hook integrality via Pascal absorption, and Heisenberg CCR.

- Verified 3 exact-Q suites covering Hook-length Plancherel sums, cycle centralizer mass sums, Catalan-hook coefficient integrality, and Heisenberg CCR
- Formalized 20 Init-only Lean 4.36.0 theorems including catalan_hook_pascal_clear, heisenberg_ccr_coeff, and lehn_sorger_grading_even (ALL_ZERO_BAD)
