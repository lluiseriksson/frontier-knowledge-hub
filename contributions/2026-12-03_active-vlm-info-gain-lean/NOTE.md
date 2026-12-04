# Rethinking Active Perception with Passive VLMs: Constructive Lean 4 Universal active-evidence reduction proving any informative view action (`1 <= g <= u`) strictly lowers posterior uncertainty `u - g < u` while conserving total information `(u - g) + g = u`

- **Original Paper:** Sangoh Lee, Sangwoo Mo, Wook-Shin Han, [arXiv:2612.03306](https://arxiv.org/abs/2612.03306)
- **Date (UTC):** 2026-12-04T02:34:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0f29fdc2280fd49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_active_vlm_info_gain.py`](src/verify_active_vlm_info_gain.py), [`lean/ActiveVlmInfoGain.lean`](lean/ActiveVlmInfoGain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sangoh Lee, Sangwoo Mo, Wook-Shin Han ([arXiv:2612.03306](https://arxiv.org/abs/2612.03306), *Rethinking Active Perception with Passive VLMs*) study Rethinking Active Perception with Passive VLMs.

## Our Verified Contribution

1. **Universal active-evidence reduction proving any informative view action (`1 <= g <= u`) strictly lowers posterior uncertainty `u - g < u` while conserving total information `(u - g) + g = u` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active Perception Evidence-Acquisition Uncertainty Reduction Bound) (Python `0/0/0`, `d0f29fdc2280fd49`):** exact-Q/integer verification.
