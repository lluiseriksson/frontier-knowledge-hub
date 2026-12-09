# Sweep #24227 — Proofs of the conjectures about the number of pairs of nondecreasing sequences subject to equality-of-zero-multiplicity and equality-of-sum constraints (`arXiv:2612.10191`, Cycle #2661)

- **Date:** 2026-12-09
- **Paper:** *Proofs of the conjectures about the number of pairs of nondecreasing sequences subject to equality-of-zero-multiplicity and equality-of-sum constraints*, `arXiv:2612.10191` (`Number Theory & Combinatorics, Integer Sequence Bijections (math.NT, math.CO)`)
- **Contribution:** [#21896 — `contributions/2026-12-09_equality_zero_mult_sequence_bijection/NOTE.md`](../contributions/2026-12-09_equality_zero_mult_sequence_bijection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24132` | **Verifier SHA-256:** `49d7e9c16c1543c6939a4a2a3e16856e8696760bc352c82497629b1a96bdeca5`
- **Verification:** **CLEAN PASS** — `python -W error verify_equality_zero_mult_sequence_bijection.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EqualityZeroMultSequenceBijection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer exhaustive S(2,2) <-> U(2,2) bijection, closed Ehrhart T(n,2) = C(n+2,2), and Hilbert series checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bijection_zero_sum, bijection_sum_converse, and two_tn2_step (ALL_ZERO_BAD)
