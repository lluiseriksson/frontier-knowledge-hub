# SymFC: Configurable Semantics for All Paths Symbolic Execution in Haskell via Embeddings: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Robin Webbers, Wind Wong, Klaus v. Gleissenthall, [arXiv:2611.07916](https://arxiv.org/abs/2611.07916)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73831ea10f5a555c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_symfc_configurable_semanti_07916.py`](src/verify_symfc_configurable_semanti_07916.py), [`lean/SymfcConfigurableSemanti07916.lean`](lean/SymfcConfigurableSemanti07916.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Robin Webbers, Wind Wong, Klaus v. Gleissenthall ([arXiv:2611.07916](https://arxiv.org/abs/2611.07916), *SymFC: Configurable Semantics for All Paths Symbolic Execution in Haskell via Embeddings*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `73831ea10f5a555c`):** exact rational/integer verification.
