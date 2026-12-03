# Weighted Barbed Congruence: Constructive Zero-Axiom Lean 4 Bisimilarity Equivalence, Context-Closure Congruence & Strict Refinement Over Ordinary Barbs

- **Original Paper:** Iwan Quemerais, [arXiv:2612.01324](https://arxiv.org/abs/2612.01324)
- **Date (UTC):** 2026-12-03T02:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12f0d0aa30beab70`), Lean 4.36.0 `5/5` (`4` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_weighted_barbed_congruence.py`](src/verify_weighted_barbed_congruence.py), [`lean/WeightedBarbedCongruence.lean`](lean/WeightedBarbedCongruence.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Iwan Quémerais ([arXiv:2612.01324](https://arxiv.org/abs/2612.01324), *Weighted Barbed Congruence*) introduces weighted barbs as a refinement of ordinary barbed bisimilarity in synchronous and asynchronous CCS and pi-calculus, simplifying direct characterizations of barbed congruence.

## Our Verified Contribution

1. **Zero-Axiom Weighted Barbed Bisimilarity & Context-Closure Congruence Metatheory (Lean 4 `5/5`, `4` axiom-free `[]`, `0 Classical.choice`):** Proves constructively over arbitrary weighted reduction systems `WRS Proc Name` and context monoids `ContextMonoid Proc Ctx`: (a) reflexivity, symmetry, and transitivity of `WBisim S` (**ZERO AXIOMS `[]`**); (b) full equivalence, inclusion `WBarbedCong ⊆ WBisim`, and context-closure congruence `∀ C p q, WBarbedCong p q -> WBarbedCong (C p) (C q)` (**ZERO AXIOMS `[]`**); and (c) strict refinement: `WBisim ⊆ OrdBisim` universally, with a 2-state separation witness where ordinary barbed bisimilarity holds while weighted barbed bisimilarity fails.
2. **112-Check Finite CCS Weighted vs Ordinary Barbed Refinement Audit (Python `0/0/0`):** Computes greatest fixpoints `|Rw| = 10 < |Ro| = 18`, verifying strict refinement, equivalence axioms, and context congruence.
