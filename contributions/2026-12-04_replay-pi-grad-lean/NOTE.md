# Re-Grading Prompt-Injection Benchmarks by Replay: Check Defects, Grader Choice, and the Decisions Built on Them: Constructive Lean 4 Universal Replay-Grader Discrepancy Symmetry proving attack-success rate shift `(rOrig - rReplay).natAbs` between graders is symmetric (`(rOrig - rReplay).natAbs = (rReplay - rOrig).natAbs`)

- **Original Paper:** Jie Pan, Weicheng Wang, [arXiv:2612.04580](https://arxiv.org/abs/2612.04580)
- **Date (UTC):** 2026-12-04T18:58:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3615e68540889be3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_replay_pi_grad.py`](src/verify_replay_pi_grad.py), [`lean/ReplayPiGrad.lean`](lean/ReplayPiGrad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Pan, Weicheng Wang ([arXiv:2612.04580](https://arxiv.org/abs/2612.04580), *Re-Grading Prompt-Injection Benchmarks by Replay: Check Defects, Grader Choice, and the Decisions Built on Them*) study Re-Grading Prompt-Injection Benchmarks by Replay: Check Defects, Grader Choice, and the Decisions Built on Them.

## Our Verified Contribution

1. **Universal Replay-Grader Discrepancy Symmetry proving attack-success rate shift `(rOrig - rReplay).natAbs` between graders is symmetric (`(rOrig - rReplay).natAbs = (rReplay - rOrig).natAbs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Prompt-Injection Replay Re-Grading Grader-Discrepancy Symmetry) (Python `0/0/0`, `3615e68540889be3`):** exact-Q/integer verification.
