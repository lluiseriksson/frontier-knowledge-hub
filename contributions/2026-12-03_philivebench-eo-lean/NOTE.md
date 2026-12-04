# PhiLiveBench: Benchmarking LLMs in Agentic Frameworks for Earth Observation: Constructive Lean 4 Universal joint-reliability upper bound proving end-to-end verified runs `j` (valid trajectory AND valid scientific answer) are bounded above by `min (j + to_only) (j + ao_only)`, exposing optimistic over-counting when trajectories and answers are scored separately

- **Original Paper:** Riccardo D'Ercole, Kaushik Pillalamarri, Eva Gmelich Meijling, Chiara Maria Cocchiara, Ranga Raju Vatsavai, Nicolas Long\'ep\'e, [arXiv:2612.03735](https://arxiv.org/abs/2612.03735)
- **Date (UTC):** 2026-12-04T04:50:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f548ce2c7c79beb0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_philivebench_eo.py`](src/verify_philivebench_eo.py), [`lean/PhilivebenchEo.lean`](lean/PhilivebenchEo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Riccardo D'Ercole, Kaushik Pillalamarri, Eva Gmelich Meijling, Chiara Maria Cocchiara, Ranga Raju Vatsavai, Nicolas Long\'ep\'e ([arXiv:2612.03735](https://arxiv.org/abs/2612.03735), *PhiLiveBench: Benchmarking LLMs in Agentic Frameworks for Earth Observation*) study PhiLiveBench: Benchmarking LLMs in Agentic Frameworks for Earth Observation.

## Our Verified Contribution

1. **Universal joint-reliability upper bound proving end-to-end verified runs `j` (valid trajectory AND valid scientific answer) are bounded above by `min (j + to_only) (j + ao_only)`, exposing optimistic over-counting when trajectories and answers are scored separately (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PhiLiveBench Earth-Observation Agent Joint Trajectory-and-Answer Upper Bound) (Python `0/0/0`, `f548ce2c7c79beb0`):** exact-Q/integer verification.
