# From Intervention to Skill: Evolving Small--large Language Model Collaboration: Constructive Lean 4 Universal Offloading Cost-Dominance Bound proving that whenever small-model calls `nSlm` and large-model interventions `nLlm` sum to `nTot` with `cSlm <= cLlm`, total collaborative cost stays bounded `nTot * cSlm <= nSlm * cSlm + nLlm * cLlm <= nTot * cLlm`

- **Original Paper:** Zhenning Shi, Ran Wei, Ning Song, Yongqi Li, [arXiv:2612.05100](https://arxiv.org/abs/2612.05100)
- **Date (UTC):** 2026-12-04T19:00:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a3dfd8ed5875f05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slm_llm_collab.py`](src/verify_slm_llm_collab.py), [`lean/SlmLlmCollab.lean`](lean/SlmLlmCollab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenning Shi, Ran Wei, Ning Song, Yongqi Li ([arXiv:2612.05100](https://arxiv.org/abs/2612.05100), *From Intervention to Skill: Evolving Small--large Language Model Collaboration*) study From Intervention to Skill: Evolving Small--large Language Model Collaboration.

## Our Verified Contribution

1. **Universal Offloading Cost-Dominance Bound proving that whenever small-model calls `nSlm` and large-model interventions `nLlm` sum to `nTot` with `cSlm <= cLlm`, total collaborative cost stays bounded `nTot * cSlm <= nSlm * cSlm + nLlm * cLlm <= nTot * cLlm` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Evolving SLM-LLM Collaboration Intervention-Reduction Cost Dominance Bound) (Python `0/0/0`, `3a3dfd8ed5875f05`):** exact-Q/integer verification.
