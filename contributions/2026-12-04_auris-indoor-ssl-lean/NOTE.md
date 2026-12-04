# Auris: Indoor Sound Source Localization by Learning What the Floor Plan Leaves Out: Constructive Lean 4 Universal indoor-multipath completeness bound proving modeling positive unmapped-clutter reflections (`1 <= rClut`) strictly augments floorplan-only multipath coverage (`rPlan < rPlan + rClut`)

- **Original Paper:** Danyil Butkovskyi, Harshvardhan Takawale, Nirupam Roy, [arXiv:2612.02041](https://arxiv.org/abs/2612.02041)
- **Date (UTC):** 2026-12-04T09:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3045b1006ecfb00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_auris_indoor_ssl.py`](src/verify_auris_indoor_ssl.py), [`lean/AurisIndoorSsl.lean`](lean/AurisIndoorSsl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Danyil Butkovskyi, Harshvardhan Takawale, Nirupam Roy ([arXiv:2612.02041](https://arxiv.org/abs/2612.02041), *Auris: Indoor Sound Source Localization by Learning What the Floor Plan Leaves Out*) study Auris: Indoor Sound Source Localization by Learning What the Floor Plan Leaves Out.

## Our Verified Contribution

1. **Universal indoor-multipath completeness bound proving modeling positive unmapped-clutter reflections (`1 <= rClut`) strictly augments floorplan-only multipath coverage (`rPlan < rPlan + rClut`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Auris Indoor Acoustic Localization Floorplan-Plus-Clutter Multipath Law) (Python `0/0/0`, `e3045b1006ecfb00`):** exact-Q/integer verification.
