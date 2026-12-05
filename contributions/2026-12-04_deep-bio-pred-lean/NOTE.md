# Can predation sustain life in the deep biosphere?: Constructive Lean 4 Universal Trophic Carbon-Transfer Deficit proving when ingested prey carbon `prey` splits into predator assimilation `gain` plus respiration loss `1 <= loss` (`gain + loss = prey`), assimilated biomass strictly satisfies `gain < prey` with `prey - gain = loss`.

- **Original Paper:** Jay T. Lennon, [arXiv:2612.04401](https://arxiv.org/abs/2612.04401)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c2b62a0d7cf953d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_deep_bio_pred.py`](src/verify_deep_bio_pred.py), [`lean/DeepBioPred.lean`](lean/DeepBioPred.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jay T. Lennon ([arXiv:2612.04401](https://arxiv.org/abs/2612.04401), *Can predation sustain life in the deep biosphere?*) study Can predation sustain life in the deep biosphere?.

## Our Verified Contribution

1. **Universal Trophic Carbon-Transfer Deficit proving when ingested prey carbon `prey` splits into predator assimilation `gain` plus respiration loss `1 <= loss` (`gain + loss = prey`), assimilated biomass strictly satisfies `gain < prey` with `prey - gain = loss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deep-Biosphere Trophic Predation Biomass-Transfer Bound) (Python `0/0/0`, `c2b62a0d7cf953d7`):** exact-Q/integer verification.
