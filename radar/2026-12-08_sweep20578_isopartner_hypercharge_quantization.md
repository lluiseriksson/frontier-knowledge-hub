# Sweep #20578 — Dark matter as an isopartner of normal matter (`arXiv:2612.11475`, Cycle #2126)

- **Date:** 2026-12-08
- **Paper:** *Dark matter as an isopartner of normal matter*, `arXiv:2612.11475` (`BSM Gauge Quantization & Dark Isopartners (hep-ph)`)
- **Contribution:** [#18792 — `contributions/2026-12-08_isopartner_hypercharge_quantization/NOTE.md`](../contributions/2026-12-08_isopartner_hypercharge_quantization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20608` | **Verifier SHA-256:** `fa8677d74ec08e92ba38141995d7cf17d08e1303c1db21f04a336d727b9fe704`
- **Verification:** **CLEAN PASS** — `python -W error verify_isopartner_hypercharge_quantization.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IsopartnerHyperchargeQuantization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q Standard Model and dark matter isopartner hypercharge multiplet assignments
- Formalized 20 Init-only Lean 4.36.0 theorems including qCharge_diff_dCharge, qCharge_doublet_step, and dCharge_neutral_iff (ALL_ZERO_BAD)
