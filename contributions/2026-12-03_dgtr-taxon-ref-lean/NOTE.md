# LLMs Probe, Experts Decide: Disagreement-Guided Taxonomy Refinement: Constructive Lean 4 Universal annotation-savings bound proving routing only recurring disagreement instances (`nDis`) to experts while skipping `1 <= nAgree` consensus items strictly beats full re-annotation (`nDis < nDis + nAgree`)

- **Original Paper:** Mengyang Qiu, Yang Gu, Jungyeul Park, [arXiv:2612.02935](https://arxiv.org/abs/2612.02935)
- **Date (UTC):** 2026-12-04T04:51:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3c70eca91b35b4d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dgtr_taxon_ref.py`](src/verify_dgtr_taxon_ref.py), [`lean/DgtrTaxonRef.lean`](lean/DgtrTaxonRef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengyang Qiu, Yang Gu, Jungyeul Park ([arXiv:2612.02935](https://arxiv.org/abs/2612.02935), *LLMs Probe, Experts Decide: Disagreement-Guided Taxonomy Refinement*) study LLMs Probe, Experts Decide: Disagreement-Guided Taxonomy Refinement.

## Our Verified Contribution

1. **Universal annotation-savings bound proving routing only recurring disagreement instances (`nDis`) to experts while skipping `1 <= nAgree` consensus items strictly beats full re-annotation (`nDis < nDis + nAgree`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Disagreement-Guided Taxonomy Refinement Human-Effort Reduction Bound) (Python `0/0/0`, `f3c70eca91b35b4d`):** exact-Q/integer verification.
