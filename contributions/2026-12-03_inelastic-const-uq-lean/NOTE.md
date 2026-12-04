# Statistical model distillation for discovery of inelastic constitutive models with quantified uncertainty: Constructive Lean 4 Universal small-strain elastoplastic equivalence proving total strain `e_el + e_pl` equals purely elastic strain `e_el` IFF inelastic plastic strain vanishes (`e_pl = 0`)

- **Original Paper:** Atharva Potnis, Jorge-Humberto Urrea-Quintero, David Anton, Henning Wessels, [arXiv:2612.02550](https://arxiv.org/abs/2612.02550)
- **Date (UTC):** 2026-12-04T04:50:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b12d7d5f22a0f1fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_inelastic_const_uq.py`](src/verify_inelastic_const_uq.py), [`lean/InelasticConstUq.lean`](lean/InelasticConstUq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Atharva Potnis, Jorge-Humberto Urrea-Quintero, David Anton, Henning Wessels ([arXiv:2612.02550](https://arxiv.org/abs/2612.02550), *Statistical model distillation for discovery of inelastic constitutive models with quantified uncertainty*) study Statistical model distillation for discovery of inelastic constitutive models with quantified uncertainty.

## Our Verified Contribution

1. **Universal small-strain elastoplastic equivalence proving total strain `e_el + e_pl` equals purely elastic strain `e_el` IFF inelastic plastic strain vanishes (`e_pl = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inelastic Constitutive Model Additive Elastic-Plastic Strain Decomposition) (Python `0/0/0`, `b12d7d5f22a0f1fd`):** exact-Q/integer verification.
