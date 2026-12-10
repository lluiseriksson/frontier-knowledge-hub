# Sweep #25744 — Differential operators for the graded Farahat--Higman algebra and the Hilbert scheme of the plane (`arXiv:2612.09716`, Cycle #2843)

- **Date:** 2026-12-10
- **Paper:** *Differential operators for the graded Farahat--Higman algebra and the Hilbert scheme of the plane*, `arXiv:2612.09716` (`Algebraic Combinatorics & Hilbert Schemes, Graded Farahat-Higman Algebra (math.CO)`)
- **Contribution:** [#23233 — `contributions/2026-12-10_farahat_higman_hilbert_scheme/NOTE.md`](../contributions/2026-12-10_farahat_higman_hilbert_scheme/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25649` | **Verifier SHA-256:** `57aecfc44cfa8b8bb6a80c91da7bf29ff0025a67ea648cc17929503a19ef7c33`
- **Verification:** **CLEAN PASS** — `python -W error verify_farahat_higman.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FarahatHigmanHilbert.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Hook-length Plancherel sums, cycle centralizer mass sums, Catalan-hook coefficient integrality, and Heisenberg CCR
- Formalized 20 Init-only Lean 4.36.0 theorems including catalan_hook_pascal_clear, heisenberg_ccr_coeff, and lehn_sorger_grading_even (ALL_ZERO_BAD)
