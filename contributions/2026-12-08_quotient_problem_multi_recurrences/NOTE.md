# The Quotient Problem for Multi-Recurrence Sequences (`arXiv:2612.11408`)

- **Cycle:** `#1825` | **Contrib:** `#18336` | **Sweep:** `#19832`
- **Opportunity ID:** `OPP-2026-12-08-19862`
- **Domain:** `Number Theory & Diophantine Recurrences (math.NT)`
- **Python Verifier (`-W error`):** [`verify_quotient_problem_multi_recurrences.py`](./verify_quotient_problem_multi_recurrences.py) — `CHECKS=560`, `OVERALL: ALL PASS`, `CERT_SHA256=60a65400337c3a25cf3bfd3ed949728804b063a4c222bf2d731b16e42685397a`
- **Lean 4.36.0 Module:** [`lean/QuotientProblemMultiRecurrences.lean`](./lean/QuotientProblemMultiRecurrences.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Extends Hadamard's quotient theorem via Subspace Theorem to multi-recurrences over finitely generated subrings with rank-r Laurent polynomial UFD structure.

- Verified exact integer divisibility of P(n)U(n)/V(n) & V(n)/P(n) recurrences, finite zero-set {(0,0)} for 2^n - 3^m, and torsion-free independence over [-10,10]^2
- Formalized 20 Init-only Lean 4.36.0 theorems for Laurent UFD rank bounds, exponential difference-of-squares identities, and quotient positivity (ALL_ZERO_BAD)
