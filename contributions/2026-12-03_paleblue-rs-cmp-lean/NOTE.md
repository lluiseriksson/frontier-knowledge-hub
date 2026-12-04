# Pale Blue Dot on a Dime: Compute-Efficient Foundation Model Pretraining for Remote Sensing: Constructive Lean 4 Universal compute-budget conservation proving whenever remote-sensing pretraining uses `steps * tps <= B` compute tokens, remaining budget headroom `B - steps * tps` sums back to exact `B`

- **Original Paper:** Charith Wickrema, Eliza Mace, Heidys Cabrera, Shivangi Sarkar, Sravya Kotamraju, Eric Hughes, [arXiv:2612.03025](https://arxiv.org/abs/2612.03025)
- **Date (UTC):** 2026-12-04T04:51:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`75005018a7b9a097`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_paleblue_rs_cmp.py`](src/verify_paleblue_rs_cmp.py), [`lean/PaleblueRsCmp.lean`](lean/PaleblueRsCmp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charith Wickrema, Eliza Mace, Heidys Cabrera, Shivangi Sarkar, Sravya Kotamraju, Eric Hughes ([arXiv:2612.03025](https://arxiv.org/abs/2612.03025), *Pale Blue Dot on a Dime: Compute-Efficient Foundation Model Pretraining for Remote Sensing*) study Pale Blue Dot on a Dime: Compute-Efficient Foundation Model Pretraining for Remote Sensing.

## Our Verified Contribution

1. **Universal compute-budget conservation proving whenever remote-sensing pretraining uses `steps * tps <= B` compute tokens, remaining budget headroom `B - steps * tps` sums back to exact `B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compute-Efficient Remote-Sensing Pretraining Token-Budget Conservation) (Python `0/0/0`, `75005018a7b9a097`):** exact-Q/integer verification.
