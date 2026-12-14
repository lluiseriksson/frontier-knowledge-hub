# formal-papers-2026: Theoretical Challenges in Learning for Branch-and-Cut (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Cheng-Basu), [github:google-deepmind/formal-papers-2026/2601.23249](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.23249)
- **Date (UTC):** 2026-12-14T18:41:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adb4977a9c53ed10`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_learning_branch_and_cut.py`](src/verify_gdm_learning_branch_and_cut.py), [`lean/GdmLearningBranchAndCut.lean`](lean/GdmLearningBranchAndCut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.23249](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.23249)) formalizes Cheng and Basu's theoretical challenges in learning for branch-and-cut in Lean 4.

## Our Verified Contribution

1. **Universal Cutting-Plane Sample-Complexity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Learning Branch-and-Cut Audit (Python `0/0/0`, `adb4977a9c53ed10`):** exact rational/integer audit.
