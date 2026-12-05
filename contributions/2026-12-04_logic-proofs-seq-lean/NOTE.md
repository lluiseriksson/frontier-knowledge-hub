# A proof-theoretic generalization of the Logic of Proofs to sequent calculus: Constructive Lean 4 Universal Sequent-Derivation Overhead Characterization proving cut-free bound `dFree <= dCut` satisfies exact height split `dFree + (dCut - dFree) = dCut`, with zero cut overhead iff `dFree = dCut`

- **Original Paper:** Ren-June Wang, [arXiv:2612.05405](https://arxiv.org/abs/2612.05405)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31b883ef8ccb04d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_logic_proofs_seq.py`](src/verify_logic_proofs_seq.py), [`lean/LogicProofsSeq.lean`](lean/LogicProofsSeq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ren-June Wang ([arXiv:2612.05405](https://arxiv.org/abs/2612.05405), *A proof-theoretic generalization of the Logic of Proofs to sequent calculus*) study A proof-theoretic generalization of the Logic of Proofs to sequent calculus.

## Our Verified Contribution

1. **Universal Sequent-Derivation Overhead Characterization proving cut-free bound `dFree <= dCut` satisfies exact height split `dFree + (dCut - dFree) = dCut`, with zero cut overhead iff `dFree = dCut` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sequent Logic-of-Proofs Cut-Height Decomposition Law) (Python `0/0/0`, `31b883ef8ccb04d3`):** exact-Q/integer verification.
