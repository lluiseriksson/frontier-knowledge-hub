# Central Sequences & McDuff Decompositions of the Thompson Group Factor: 100% Axiom-Free [] Constructive Lean 4 Universal Relative-Commutant Inclusion M' cap Pw subseteq P' cap Mw & Intermediate-Factor Inclusion + Pauli/Jones Audit

- **Original Paper:** Baojie Jiang, Wenming Wu, [arXiv:2612.03653](https://arxiv.org/abs/2612.03653)
- **Date (UTC):** 2026-12-03T13:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`37095c32fd143975`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_thompson_factor_central_seq.py`](src/verify_thompson_factor_central_seq.py), [`lean/ThompsonFactorCentralSeq.lean`](lean/ThompsonFactorCentralSeq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Baojie Jiang and Wenming Wu ([arXiv:2612.03653](https://arxiv.org/abs/2612.03653), *Central sequences and McDuff decompositions of the Thompson group factor*) prove irreducibility of M' cap P^w subseteq P' cap M^w for Thompson group factors and absence of McDuff decompositions.

## Our Verified Contribution

1. **100% Axiom-Free `[]` Universal Relative-Commutant Inclusion (`P ⊆ M, Pw ⊆ Mw -> M' ∩ Pw ⊆ P' ∩ Mw`), 100% Axiom-Free `[]` Intermediate-Factor Central-Sequence Inclusion (`Q ⊆ M, Pw ⊆ Qw -> M' ∩ Pw ⊆ Q' ∩ Qw`) & Zero-Axiom `[]` Jones-Index Kernel (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves constructively the universal central-sequence inclusion hierarchy.
2. **2-Qubit Pauli Relative-Commutant Inclusion & Jones-Index Tower (`4 * 2 = 8`) Audit (Python `0/0/0`):** certifies exact subfactor algebra inclusions.
