# Sweep #20690 — Surface sheaves on Calabi-Yau threefolds III. Behrend weights on singular sections and the period identity (`arXiv:2612.11202`, Cycle #2238)

- **Date:** 2026-12-08
- **Paper:** *Surface sheaves on Calabi-Yau threefolds III. Behrend weights on singular sections and the period identity*, `arXiv:2612.11202` (`Calabi-Yau 3-Folds & Donaldson-Thomas Behrend Functions (math.AG)`)
- **Contribution:** [#18904 — `contributions/2026-12-08_calabi_yau_behrend_parity_sign/NOTE.md`](../contributions/2026-12-08_calabi_yau_behrend_parity_sign/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20720` | **Verifier SHA-256:** `50c00f9b64f96dd4b1c8400e39f7b5339126cdb069d503e89e977e111c42391b`
- **Verification:** **CLEAN PASS** — `python -W error verify_calabi_yau_behrend_parity_sign.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CalabiYauBehrendParitySign.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hilbert-scheme point sectors confirming Behrend pushforward involution and alternating sign parity
- Formalized 20 Init-only Lean 4.36.0 theorems including pushBehrend_preserves_sq, z2_prod_unit, and pushBehrend_step_neg (ALL_ZERO_BAD)
