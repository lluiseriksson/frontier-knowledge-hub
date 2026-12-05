# Efficient optimal Clifford synthesis with global interactions: Constructive Lean 4 Universal Global-vs-Local Entangling Gate Reduction proving global-interaction Clifford synthesis cost `1 <= gGlob < gLoc` strictly lowers entangling-layer count with positive savings `1 <= gLoc - gGlob ∧ gLoc - gGlob < gLoc` and exact identity `gGlob + (gLoc - gGlob) = gLoc`.

- **Original Paper:** Jonathan Nemirovsky, Lee Peleg, Amit Ben Kish, Yotam Shapira, [arXiv:2612.06108](https://arxiv.org/abs/2612.06108)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`367acc2f6b202e05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_glob_cliff_syn.py`](src/verify_glob_cliff_syn.py), [`lean/GlobCliffSyn.lean`](lean/GlobCliffSyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan Nemirovsky, Lee Peleg, Amit Ben Kish, Yotam Shapira ([arXiv:2612.06108](https://arxiv.org/abs/2612.06108), *Efficient optimal Clifford synthesis with global interactions*) study Efficient optimal Clifford synthesis with global interactions.

## Our Verified Contribution

1. **Universal Global-vs-Local Entangling Gate Reduction proving global-interaction Clifford synthesis cost `1 <= gGlob < gLoc` strictly lowers entangling-layer count with positive savings `1 <= gLoc - gGlob ∧ gLoc - gGlob < gLoc` and exact identity `gGlob + (gLoc - gGlob) = gLoc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Global-Interaction Optimal Clifford Synthesis Gate-Count Savings) (Python `0/0/0`, `367acc2f6b202e05`):** exact-Q/integer verification.
