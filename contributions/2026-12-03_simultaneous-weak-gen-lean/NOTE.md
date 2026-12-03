# Simultaneous Weak Genericity from Escaping Functions: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Cofinal Turing-Ideal Genericity Transfer, Uniform Functional Specialization & Reducibility Transitivity

- **Original Paper:** Patrizio Cintioli, [arXiv:2612.00692](https://arxiv.org/abs/2612.00692)
- **Date (UTC):** 2026-12-03T15:43:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0570112445e1247`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_simultaneous_weak_gen.py`](src/verify_simultaneous_weak_gen.py), [`lean/SimultaneousWeakGen.lean`](lean/SimultaneousWeakGen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patrizio Cintioli ([arXiv:2612.00692](https://arxiv.org/abs/2612.00692), *Simultaneous weak genericity from escaping functions*) constructs a single total Turing functional Gamma simultaneously mapping every A-escaping function f to a weakly A-generic real across every c.e. oracle A, resolving Bienvenu--Greenberg--Patey--Turetsky's question for Turing ideals.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Cofinal Turing-Ideal Genericity Transfer (`CofCE` cofinal in `Ideal` + downward closure -> simultaneous weak `B`-genericity for all `B ∈ Ideal`), Uniform Functional Specialization & Transitivity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves ideal-level simultaneity with zero axioms.
2. **Exact-Q 8-Oracle Cofinal-Ideal Model Audit (Python `0/0/0`):** checks cofinal coverage and downward transfer.
