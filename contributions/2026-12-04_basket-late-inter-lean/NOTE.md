# Revisiting Self-Attention via Tailored Late-Interaction for Basket Completion: Modeling Product Complementarity and Purchase Intent in Retail: Constructive Lean 4 Universal late-interaction efficiency proving independently encoding `3 <= B` basket items and `2 <= C` candidate products (`B + C`) requires strictly fewer encoder passes than pairwise cross-encoding (`B + C < B * C`)

- **Original Paper:** Vincent Auriau, Micha{ë}l Teboul, Martin Mo{\vz}ina, Emmanuel Malherbe, [arXiv:2612.01323](https://arxiv.org/abs/2612.01323)
- **Date (UTC):** 2026-12-04T09:45:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b51d946b9e7a7d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_basket_late_inter.py`](src/verify_basket_late_inter.py), [`lean/BasketLateInter.lean`](lean/BasketLateInter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vincent Auriau, Micha{ë}l Teboul, Martin Mo{\vz}ina, Emmanuel Malherbe ([arXiv:2612.01323](https://arxiv.org/abs/2612.01323), *Revisiting Self-Attention via Tailored Late-Interaction for Basket Completion: Modeling Product Complementarity and Purchase Intent in Retail*) study Revisiting Self-Attention via Tailored Late-Interaction for Basket Completion: Modeling Product Complementarity and Purchase Intent in Retail.

## Our Verified Contribution

1. **Universal late-interaction efficiency proving independently encoding `3 <= B` basket items and `2 <= C` candidate products (`B + C`) requires strictly fewer encoder passes than pairwise cross-encoding (`B + C < B * C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Retail Basket-Completion Late-Interaction Encoding Dominance) (Python `0/0/0`, `8b51d946b9e7a7d7`):** exact-Q/integer verification.
