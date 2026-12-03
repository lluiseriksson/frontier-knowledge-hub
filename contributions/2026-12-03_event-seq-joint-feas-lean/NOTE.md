# Joint feasibility of event-sequence statistics under count and calendar constraints: Constructive Lean 4 Universal Exact Pairwise-Feasible / Jointly-Impossible Obstruction & Zero-Axiom Refutation

- **Original Paper:** Colin Priest, [arXiv:2612.00667](https://arxiv.org/abs/2612.00667)
- **Date (UTC):** 2026-12-03T17:03:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cb7fb32bf6283a1d`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_event_seq_joint_feas.py`](src/verify_event_seq_joint_feas.py), [`lean/EventSeqJointFeas.lean`](lean/EventSeqJointFeas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Colin Priest ([arXiv:2612.00667](https://arxiv.org/abs/2612.00667), *Joint feasibility of event-sequence statistics under count and calendar constraints*) prove summary vectors can be pairwise feasible yet jointly impossible and build an exact-rational exclusion certificate checker across 28 sequence summaries.

## Our Verified Contribution

1. **Universal Exact Pairwise-Feasible / Jointly-Impossible Obstruction & Zero-Axiom Refutation (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact Exhaustive 28-Tuple Pairwise-vs-Triple Witness Audit (Python `0/0/0`, `cb7fb32bf6283a1d`):** exact-Q/integer verification.
