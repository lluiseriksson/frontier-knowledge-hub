# Rely-Guarantee Verification of Queue Locks with Proof Support in Isabelle/HOL: Constructive Lean 4 Universal Queue-Lock Invariant proving serving ticket `head` plus waiting threads `nWait` equals next-issued ticket `tail` (`head <= tail ∧ tail - head = nWait`)

- **Original Paper:** Roger C. Su, Peter Höfner, Robert J. Colvin, Scott Heiner, [arXiv:2612.04726](https://arxiv.org/abs/2612.04726)
- **Date (UTC):** 2026-12-04T18:59:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1bb8ede9cc51db58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rely_guar_qlock.py`](src/verify_rely_guar_qlock.py), [`lean/RelyGuarQlock.lean`](lean/RelyGuarQlock.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roger C. Su, Peter Höfner, Robert J. Colvin, Scott Heiner ([arXiv:2612.04726](https://arxiv.org/abs/2612.04726), *Rely-Guarantee Verification of Queue Locks with Proof Support in Isabelle/HOL*) study Rely-Guarantee Verification of Queue Locks with Proof Support in Isabelle/HOL.

## Our Verified Contribution

1. **Universal Queue-Lock Invariant proving serving ticket `head` plus waiting threads `nWait` equals next-issued ticket `tail` (`head <= tail ∧ tail - head = nWait`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rely-Guarantee FIFO Queue-Lock Ticket-Queue Length Conservation) (Python `0/0/0`, `1bb8ede9cc51db58`):** exact-Q/integer verification.
