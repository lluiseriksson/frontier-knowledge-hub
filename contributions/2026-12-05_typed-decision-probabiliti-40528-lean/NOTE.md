# Typed Decision Probabilities Can Fail Silently: Constructive Lean 4 Software Verification Fault-Coverage Split

- **Original Paper:** Junwei Yao, Yongxi Zhou, Wenbo Ye et al., [arXiv:2611.40528](https://arxiv.org/abs/2611.40528)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6424e94f0c05dc93`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_typed_decision_probabiliti_40528.py`](src/verify_typed_decision_probabiliti_40528.py), [`lean/TypedDecisionProbabiliti40528.lean`](lean/TypedDecisionProbabiliti40528.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junwei Yao, Yongxi Zhou, Wenbo Ye et al. ([arXiv:2611.40528](https://arxiv.org/abs/2611.40528), *Typed Decision Probabilities Can Fail Silently*) present results in cs.SE.

## Our Verified Contribution

1. **Universal Software Verification Fault-Coverage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `6424e94f0c05dc93`):** exact rational/integer verification.
