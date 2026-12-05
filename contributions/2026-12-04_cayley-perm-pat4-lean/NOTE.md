# Length-four pattern avoidance in Cayley permutations via combinatorial species: Constructive Lean 4 Universal Species Avoidance Complement proving pattern-avoiding Cayley count `nAvoid <= nTot` satisfies `nAvoid + (nTot - nAvoid) = nTot`, with zero pattern-containing permutations iff every Cayley word avoids the pattern (`nAvoid = nTot`)

- **Original Paper:** Sebastian Song, [arXiv:2612.04388](https://arxiv.org/abs/2612.04388)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e260b832c8bc256`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cayley_perm_pat4.py`](src/verify_cayley_perm_pat4.py), [`lean/CayleyPermPat4.lean`](lean/CayleyPermPat4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Song ([arXiv:2612.04388](https://arxiv.org/abs/2612.04388), *Length-four pattern avoidance in Cayley permutations via combinatorial species*) study Length-four pattern avoidance in Cayley permutations via combinatorial species.

## Our Verified Contribution

1. **Universal Species Avoidance Complement proving pattern-avoiding Cayley count `nAvoid <= nTot` satisfies `nAvoid + (nTot - nAvoid) = nTot`, with zero pattern-containing permutations iff every Cayley word avoids the pattern (`nAvoid = nTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cayley-Permutation Length-Four Pattern-Avoidance Complement Law) (Python `0/0/0`, `2e260b832c8bc256`):** exact-Q/integer verification.
