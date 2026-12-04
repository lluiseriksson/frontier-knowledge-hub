# A Secure, End-to-End Encrypted Protocol for Item Tracking via BLE Beacons: Constructive Lean 4 Universal Ephemeral-Epoch Non-Reuse proving that strictly increasing beacon key-rotation epochs `e1 < e2` and `e2 < e3` guarantee all three ephemeral identifiers belong to pairwise distinct epochs `e1 ≠ e2 ∧ e2 ≠ e3 ∧ e1 ≠ e3`

- **Original Paper:** Avinatan Hassidim, David Lazarov, Yossi Matias, Moti Yung, [arXiv:2612.05430](https://arxiv.org/abs/2612.05430)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3873412c5291fd23`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ble_beacon_e2ee.py`](src/verify_ble_beacon_e2ee.py), [`lean/BleBeaconE2ee.lean`](lean/BleBeaconE2ee.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Avinatan Hassidim, David Lazarov, Yossi Matias, Moti Yung ([arXiv:2612.05430](https://arxiv.org/abs/2612.05430), *A Secure, End-to-End Encrypted Protocol for Item Tracking via BLE Beacons*) study A Secure, End-to-End Encrypted Protocol for Item Tracking via BLE Beacons.

## Our Verified Contribution

1. **Universal Ephemeral-Epoch Non-Reuse proving that strictly increasing beacon key-rotation epochs `e1 < e2` and `e2 < e3` guarantee all three ephemeral identifiers belong to pairwise distinct epochs `e1 ≠ e2 ∧ e2 ≠ e3 ∧ e1 ≠ e3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (End-to-End Encrypted BLE-Beacon Item Tracking Ephemeral-Key Rotation Unlinkability) (Python `0/0/0`, `3873412c5291fd23`):** exact-Q/integer verification.
