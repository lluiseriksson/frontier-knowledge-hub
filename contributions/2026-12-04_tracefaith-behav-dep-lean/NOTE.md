# TraceFaith: Evaluating Behavioral Dependence on Multimodal Reasoning Traces: Constructive Lean 4 Universal trace-intervention audit proving behaviorally trace-dependent flips `f` and trace-invariant answers `u` satisfy `f <= f + u` and exact invariant count `(f + u) - f = u`

- **Original Paper:** Kayler Tee, Hangwei Qian, [arXiv:2612.01762](https://arxiv.org/abs/2612.01762)
- **Date (UTC):** 2026-12-04T09:44:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58de1bd472d61227`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tracefaith_behav_dep.py`](src/verify_tracefaith_behav_dep.py), [`lean/TracefaithBehavDep.lean`](lean/TracefaithBehavDep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kayler Tee, Hangwei Qian ([arXiv:2612.01762](https://arxiv.org/abs/2612.01762), *TraceFaith: Evaluating Behavioral Dependence on Multimodal Reasoning Traces*) study TraceFaith: Evaluating Behavioral Dependence on Multimodal Reasoning Traces.

## Our Verified Contribution

1. **Universal trace-intervention audit proving behaviorally trace-dependent flips `f` and trace-invariant answers `u` satisfy `f <= f + u` and exact invariant count `(f + u) - f = u` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TraceFaith Multimodal Reasoning-Trace Behavioral-Flip Partition) (Python `0/0/0`, `58de1bd472d61227`):** exact-Q/integer verification.
