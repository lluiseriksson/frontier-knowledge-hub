# Sweep #4870 — Rely-Guarantee Verification of Queue Locks with Proof Support in Isabelle/HOL: Constructive Lean 4 Universal Queue-Lock Invariant proving serving ticket `head` plus waiting threads `nWait` equals next-issued ticket `tail` (`head <= tail ∧ tail - head = nWait`) (`arXiv:2612.04726`)

- **Date (UTC):** 2026-12-04T18:59:01Z
- **Original author(s):** Roger C. Su, Peter Höfner, Robert J. Colvin, Scott Heiner ([arXiv:2612.04726](https://arxiv.org/abs/2612.04726))
- **Contribution:** `contributions/2026-12-04_rely-guar-qlock-lean` (#4724)
- **Verification:** Python `0/0/0` (`1bb8ede9cc51db58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Queue-Lock Invariant proving serving ticket `head` plus waiting threads `nWait` equals next-issued ticket `tail` (`head <= tail ∧ tail - head = nWait`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Rely-Guarantee FIFO Queue-Lock Ticket-Queue Length Conservation) (`0/0/0`):** exact arithmetic audit (`1bb8ede9cc51db58`).
