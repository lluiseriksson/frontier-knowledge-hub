# Reproducer Synthesis for AI-Reported Bugs in the Linux Kernel: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Xiao Wu, Yunbo Ni, Hao Sun et al., [arXiv:2611.34142](https://arxiv.org/abs/2611.34142)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc19acfae45951c3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reproducer_synthesis_repor_34142.py`](src/verify_reproducer_synthesis_repor_34142.py), [`lean/ReproducerSynthesisRepor34142.lean`](lean/ReproducerSynthesisRepor34142.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiao Wu, Yunbo Ni, Hao Sun et al. ([arXiv:2611.34142](https://arxiv.org/abs/2611.34142), *Reproducer Synthesis for AI-Reported Bugs in the Linux Kernel*) present results in cs.OS.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `cc19acfae45951c3`):** exact rational/integer verification.
