# Distilling Model-Inherent Reasoning Circuit for Large Language Models: Constructive Lean 4 Universal joint-KD alignment criterion proving composite output-plus-circuit divergence `lOut + lCirc` vanishes IFF both output distribution gap (`lOut = 0`) and internal reasoning-circuit gap (`lCirc = 0`) vanish simultaneously

- **Original Paper:** Wenshui Luo, Jialiang Tang, Jie Yang, Chen Gong, [arXiv:2612.03091](https://arxiv.org/abs/2612.03091)
- **Date (UTC):** 2026-12-04T04:51:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4ad334ec5333a49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_distill_rcirc.py`](src/verify_distill_rcirc.py), [`lean/DistillRcirc.lean`](lean/DistillRcirc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenshui Luo, Jialiang Tang, Jie Yang, Chen Gong ([arXiv:2612.03091](https://arxiv.org/abs/2612.03091), *Distilling Model-Inherent Reasoning Circuit for Large Language Models*) study Distilling Model-Inherent Reasoning Circuit for Large Language Models.

## Our Verified Contribution

1. **Universal joint-KD alignment criterion proving composite output-plus-circuit divergence `lOut + lCirc` vanishes IFF both output distribution gap (`lOut = 0`) and internal reasoning-circuit gap (`lCirc = 0`) vanish simultaneously (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reasoning-Circuit Knowledge Distillation Joint Alignment Equivalence) (Python `0/0/0`, `b4ad334ec5333a49`):** exact-Q/integer verification.
