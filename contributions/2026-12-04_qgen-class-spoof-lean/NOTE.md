# Train classically, deploy classically: spoofing quantum generative modeling?: Constructive Lean 4 Universal surrogate-inference cost dominance proving cheaper per-sample classical evaluation (`cCls < cQPU`) strictly reduces total deployment cost across `1 <= S` generated samples (`S * cCls < S * cQPU`)

- **Original Paper:** Giulio Crognaletti, Joachim Favre, Mattia Robbiano, Cenk Tüysüz, Mario Herrero-Gonzalez, Manuel S. Rudolph, [arXiv:2612.00529](https://arxiv.org/abs/2612.00529)
- **Date (UTC):** 2026-12-04T07:17:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ab8d06695cea539`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qgen_class_spoof.py`](src/verify_qgen_class_spoof.py), [`lean/QgenClassSpoof.lean`](lean/QgenClassSpoof.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giulio Crognaletti, Joachim Favre, Mattia Robbiano, Cenk Tüysüz, Mario Herrero-Gonzalez, Manuel S. Rudolph ([arXiv:2612.00529](https://arxiv.org/abs/2612.00529), *Train classically, deploy classically: spoofing quantum generative modeling?*) study Train classically, deploy classically: spoofing quantum generative modeling?.

## Our Verified Contribution

1. **Universal surrogate-inference cost dominance proving cheaper per-sample classical evaluation (`cCls < cQPU`) strictly reduces total deployment cost across `1 <= S` generated samples (`S * cCls < S * cQPU`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Classical-Surrogate Generative Deployment Cost-Dominance Law) (Python `0/0/0`, `3ab8d06695cea539`):** exact-Q/integer verification.
