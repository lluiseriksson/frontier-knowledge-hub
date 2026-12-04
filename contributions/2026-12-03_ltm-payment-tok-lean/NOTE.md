# Scalable Tokenization of Transactional Payment Data for Generative AI Modeling: Constructive Lean 4 Universal embedding-table compression proving replacing raw high-cardinality vocabulary `vr` with compositional vocabulary `vc <= vr` of embedding width `d` saves exact `(vr - vc) * d` parameters

- **Original Paper:** Ngoc Minh Tran, Arjun Dussa, Stephen P. Flinter, James Conway, [arXiv:2612.03736](https://arxiv.org/abs/2612.03736)
- **Date (UTC):** 2026-12-04T04:50:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3129e8976fee4067`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ltm_payment_tok.py`](src/verify_ltm_payment_tok.py), [`lean/LtmPaymentTok.lean`](lean/LtmPaymentTok.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ngoc Minh Tran, Arjun Dussa, Stephen P. Flinter, James Conway ([arXiv:2612.03736](https://arxiv.org/abs/2612.03736), *Scalable Tokenization of Transactional Payment Data for Generative AI Modeling*) study Scalable Tokenization of Transactional Payment Data for Generative AI Modeling.

## Our Verified Contribution

1. **Universal embedding-table compression proving replacing raw high-cardinality vocabulary `vr` with compositional vocabulary `vc <= vr` of embedding width `d` saves exact `(vr - vc) * d` parameters (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Large Tabular Model Payment-Data Compositional Vocabulary-Table Savings) (Python `0/0/0`, `3129e8976fee4067`):** exact-Q/integer verification.
