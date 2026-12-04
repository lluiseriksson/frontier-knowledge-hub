# Skill Scores Tailored to Application-Specific Preferences: Constructive Lean 4 Universal skill-score numerator-denominator bound proving any model beating baseline without exceeding perfect score (`sBase < sMod <= sPerf`) satisfies positive skill gain (`1 <= sMod - sBase`) bounded by total headroom (`sMod - sBase <= sPerf - sBase`)

- **Original Paper:** Sébastien Piérard, Adrien Deliège, Anaïs Halin, Anthony Cioppa, Marc Van Droogenbroeck, [arXiv:2612.00085](https://arxiv.org/abs/2612.00085)
- **Date (UTC):** 2026-12-04T07:17:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`63f43f0a1ff36cb0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_app_skill_score.py`](src/verify_app_skill_score.py), [`lean/AppSkillScore.lean`](lean/AppSkillScore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sébastien Piérard, Adrien Deliège, Anaïs Halin, Anthony Cioppa, Marc Van Droogenbroeck ([arXiv:2612.00085](https://arxiv.org/abs/2612.00085), *Skill Scores Tailored to Application-Specific Preferences*) study Skill Scores Tailored to Application-Specific Preferences.

## Our Verified Contribution

1. **Universal skill-score numerator-denominator bound proving any model beating baseline without exceeding perfect score (`sBase < sMod <= sPerf`) satisfies positive skill gain (`1 <= sMod - sBase`) bounded by total headroom (`sMod - sBase <= sPerf - sBase`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Application-Specific Skill-Score Normalization Headroom Bound) (Python `0/0/0`, `63f43f0a1ff36cb0`):** exact-Q/integer verification.
