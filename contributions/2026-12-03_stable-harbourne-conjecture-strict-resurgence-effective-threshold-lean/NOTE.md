# Stable Harbourne Conjecture and Expected Resurgence: Constructive Lean 4 Effective Stability Threshold m_0 = q*(h - 1) from Strict Resurgence rho < h & ELS Gap

- **Original Paper:** Sankhaneel Bisui, Tai Huy Ha & Dipendranath Mahato, [arXiv:2612.03012](https://arxiv.org/abs/2612.03012)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7aa868d485c80ed`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_stable_harbourne_resurgence.py`](src/verify_stable_harbourne_resurgence.py), [`lean/StableHarbourneResurgence.lean`](lean/StableHarbourneResurgence.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sankhaneel Bisui, Tai Huy Ha, and Dipendranath Mahato ([arXiv:2612.03012](https://arxiv.org/abs/2612.03012), *Stable Harbourne conjecture and expected resurgence*) prove the stable Harbourne conjecture for radical ideals in arbitrary Noetherian regular rings by establishing strict resurgence `rho(I) < h` for every proper radical ideal of big height `h >= 2`, together with the Harbourne-Huneke containment in big height `2`.

## Our Verified Contribution

1. **Constructive Effective Stable-Harbourne Engine (`rho < h => m_0 = q*(h - 1)`), ELS Gap & `h = 2` Regime (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL natural numbers `h >= 2, q >= 1, p, m`: (a) strict ELS improvement `m <= h*m - h + 1 < h*m` with exact gap `h - 1 >= 1`; (b) **effective Bisui-Ha-Mahato stability implication**: ANY rational strict resurgence `rho = p / q < h` (`p < h*q`) forces `p * m <= (h*m - h + 1) * q` for EVERY `m >= q*(h - 1)` (explicit constructive threshold for `I^{(h*m - h + 1)} subseteq I^m`!); and (c) big-height-2 Harbourne-Huneke stabilization `p*m <= (2*m - 1)*q` for all `m >= q`.
2. **2,470-Case Resurgence-to-Stable-Harbourne & Benchmark Ideal Audit (Python `0/0/0`):** Audits `280` ELS-vs-Harbourne gaps, `2,184` rational strict-resurgence stability thresholds `m_0 = q*(h - 1)`, and `6` classic `P^2`/star/Fermat benchmark ideals.
