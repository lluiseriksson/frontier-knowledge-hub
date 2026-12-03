# Sequential Scoring Rules in Rank Aggregation: Constructive Lean 4 Universal Borda Single-Ballot Conservation, 3-Candidate Pairwise Antisymmetry Sum & Zero-Axiom [] Borda-vs-Condorcet Separation Kernel

- **Original Paper:** Patrick Lederer, [arXiv:2612.04276](https://arxiv.org/abs/2612.04276)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c9b745cc3b89241a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sequential_scoring_borda_condorcet.py`](src/verify_sequential_scoring_borda_condorcet.py), [`lean/SequentialScoringBordaCondorcet.lean`](lean/SequentialScoringBordaCondorcet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patrick Lederer ([arXiv:2612.04276](https://arxiv.org/abs/2612.04276), *Characterizations of Sequential Scoring Rules in Rank Aggregation*) gives axiomatic characterizations of sequential positional scoring rules for rank aggregation.

## Our Verified Contribution

1. **Universal Borda Single-Ballot Sum Step, Universal 3-Candidate Pairwise-Antisymmetry Conservation `sum w_ab = 3*n` & Zero-Axiom `[]` Condorcet-Cycle & 5-Voter Borda-vs-Condorcet Separation (`6 < 7`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Borda/pairwise conservation and certifies strict Borda failure on a Condorcet winner with zero axioms.
2. **4-Candidate Borda=Pairwise-Victory Equivalence, Condorcet 3-Cycle & Positional-Scoring Conservation Audit (Python `0/0/0`):** verifies exact row-sum identity and `5`-voter separation.
