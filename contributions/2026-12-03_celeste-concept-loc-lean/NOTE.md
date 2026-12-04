# CELESTE: Grounding Concept-Based Explanations in What the Classifier Sees: Constructive Lean 4 Universal visual-grounding area bound proving any localized concept box `(wb <= wi, hb <= hi)` covers at most `wb * hb <= wi * hi` pixels, isolating concept evidence from `wi * hi - wb * hb` background pixels

- **Original Paper:** Eleonora Poeta, Lorenzo Vaiani, Eliana Pastor, Tania Cerquitelli, Luca Cagliero, Elena Baralis, [arXiv:2612.03950](https://arxiv.org/abs/2612.03950)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4437ec25fd7c7008`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_celeste_concept_loc.py`](src/verify_celeste_concept_loc.py), [`lean/CelesteConceptLoc.lean`](lean/CelesteConceptLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eleonora Poeta, Lorenzo Vaiani, Eliana Pastor, Tania Cerquitelli, Luca Cagliero, Elena Baralis ([arXiv:2612.03950](https://arxiv.org/abs/2612.03950), *CELESTE: Grounding Concept-Based Explanations in What the Classifier Sees*) study CELESTE: Grounding Concept-Based Explanations in What the Classifier Sees.

## Our Verified Contribution

1. **Universal visual-grounding area bound proving any localized concept box `(wb <= wi, hb <= hi)` covers at most `wb * hb <= wi * hi` pixels, isolating concept evidence from `wi * hi - wb * hb` background pixels (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CELESTE Concept-Grounded Visual Evidence Bounding-Box Area Containment) (Python `0/0/0`, `4437ec25fd7c7008`):** exact-Q/integer verification.
