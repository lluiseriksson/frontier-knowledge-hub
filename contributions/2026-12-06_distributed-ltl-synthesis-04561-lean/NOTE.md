# Distributed LTL Synthesis under Arbitrary Message Adversaries: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Benedikt Bollig, Patricia Bouyer-Decitre, Matthias Függer et al., [arXiv:2611.04561](https://arxiv.org/abs/2611.04561)
- **Date (UTC):** 2026-12-06T07:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0356edbac6f3bf04`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_distributed_ltl_synthesis_04561.py`](src/verify_distributed_ltl_synthesis_04561.py), [`lean/DistributedLtlSynthesis04561.lean`](lean/DistributedLtlSynthesis04561.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benedikt Bollig, Patricia Bouyer-Decitre, Matthias Függer et al. ([arXiv:2611.04561](https://arxiv.org/abs/2611.04561), *Distributed LTL Synthesis under Arbitrary Message Adversaries*) present results in cs.DC.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `0356edbac6f3bf04`):** exact rational/integer verification.
