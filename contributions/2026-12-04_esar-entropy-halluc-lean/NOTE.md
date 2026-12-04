# ESAR: How Entropy-Based Methods can improve Hallucination Detection in LLMs: Constructive Lean 4 Universal entropy-separation margin proving whenever factual generation entropy falls strictly below threshold `tau` and hallucinated entropy strictly exceeds `tau` (`hF < tau` and `tau < hH`), the decision gap decomposes additively (`hH - hF = (hH - tau) + (tau - hF)`)

- **Original Paper:** Jasko Miebs, Falko Baustian, [arXiv:2612.01308](https://arxiv.org/abs/2612.01308)
- **Date (UTC):** 2026-12-04T09:45:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e9b8ab8f3bf7a04`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_esar_entropy_halluc.py`](src/verify_esar_entropy_halluc.py), [`lean/EsarEntropyHalluc.lean`](lean/EsarEntropyHalluc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jasko Miebs, Falko Baustian ([arXiv:2612.01308](https://arxiv.org/abs/2612.01308), *ESAR: How Entropy-Based Methods can improve Hallucination Detection in LLMs*) study ESAR: How Entropy-Based Methods can improve Hallucination Detection in LLMs.

## Our Verified Contribution

1. **Universal entropy-separation margin proving whenever factual generation entropy falls strictly below threshold `tau` and hallucinated entropy strictly exceeds `tau` (`hF < tau` and `tau < hH`), the decision gap decomposes additively (`hH - hF = (hH - tau) + (tau - hF)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ESAR Entropy-Threshold Hallucination Separation Margin) (Python `0/0/0`, `7e9b8ab8f3bf7a04`):** exact-Q/integer verification.
