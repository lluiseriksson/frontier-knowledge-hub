# Surface sheaves on Calabi-Yau threefolds III. Behrend weights on singular sections and the period identity (`arXiv:2612.11202`)

- **Cycle:** `#2238` | **Contrib:** `#18904` | **Sweep:** `#20690`
- **Opportunity ID:** `OPP-2026-12-08-20720`
- **Domain:** `Calabi-Yau 3-Folds & Donaldson-Thomas Behrend Functions (math.AG)`
- **Python Verifier (`-W error`):** [`verify_calabi_yau_behrend_parity_sign.py`](./verify_calabi_yau_behrend_parity_sign.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=50c00f9b64f96dd4b1c8400e39f7b5339126cdb069d503e89e977e111c42391b`
- **Lean 4.36.0 Module:** [`lean/CalabiYauBehrendParitySign.lean`](./lean/CalabiYauBehrendParitySign.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Behrend Z_2 pushforward parity involution (-1)^{4-n} magnitude preservation nu_push^2 = nu^2 and quintic period linearity.

- Verified 3 exact-Q Hilbert-scheme point sectors confirming Behrend pushforward involution and alternating sign parity
- Formalized 20 Init-only Lean 4.36.0 theorems including pushBehrend_preserves_sq, z2_prod_unit, and pushBehrend_step_neg (ALL_ZERO_BAD)
