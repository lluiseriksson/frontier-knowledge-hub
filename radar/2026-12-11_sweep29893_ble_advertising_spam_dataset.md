# Sweep #29893 — Bluetooth Low Energy in the Crosshairs: An Open Advertising-Layer Dataset and Lessons Learned from Spam Attack Analysis (`arXiv:2612.15408`, Cycle #3432)

- **Date:** 2026-12-11
- **Paper:** *Bluetooth Low Energy in the Crosshairs: An Open Advertising-Layer Dataset and Lessons Learned from Spam Attack Analysis*, `arXiv:2612.15408` (`Cryptography and Security (cs.CR); Emerging Technologies (cs.ET)`)
- **Contribution:** [#26802 — `contributions/2026-12-11_ble_advertising_spam_dataset/NOTE.md`](../contributions/2026-12-11_ble_advertising_spam_dataset/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-29798` | **Verifier SHA-256:** `92e5a32807ab98f20386f097c9a0dc6e43f4698ccb64ff97305f06e3befee388`
- **Verification:** **CLEAN PASS** — `python -W error verify_ble_advertising_spam_dataset.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BleAdvertisingSpamDataset.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q BLE security suites confirming 10 Hz rate indistinguishability vs 600x MAC churn gap, legacy 37-byte PDU limits, and 5.7M+ packet statistics
- Formalized 20 Init-only Lean 4.36.0 theorems including address_churn_spam_exceeds_benign, ble_legacy_pdu_max_payload, and forged_adv_channel_count (ALL_ZERO_BAD)
