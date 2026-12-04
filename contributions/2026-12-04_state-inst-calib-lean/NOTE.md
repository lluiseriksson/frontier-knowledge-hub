# Known by Construction: Calibrating Model-State Instruments Against Models Whose State Was Installed, Hidden, or Never Present: Constructive Lean 4 Universal instrument calibration separation proving strict response ordering across never-present, hidden, and installed control models (`sAbs < sHid` and `sHid < sInst`) decomposes total dynamic range additively (`sInst - sAbs = (sInst - sHid) + (sHid - sAbs)`)

- **Original Paper:** Manan Wadhwa, Shivam Dubey, [arXiv:2612.01670](https://arxiv.org/abs/2612.01670)
- **Date (UTC):** 2026-12-04T09:44:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`382e47dcd2c7d863`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_state_inst_calib.py`](src/verify_state_inst_calib.py), [`lean/StateInstCalib.lean`](lean/StateInstCalib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manan Wadhwa, Shivam Dubey ([arXiv:2612.01670](https://arxiv.org/abs/2612.01670), *Known by Construction: Calibrating Model-State Instruments Against Models Whose State Was Installed, Hidden, or Never Present*) study Known by Construction: Calibrating Model-State Instruments Against Models Whose State Was Installed, Hidden, or Never Present.

## Our Verified Contribution

1. **Universal instrument calibration separation proving strict response ordering across never-present, hidden, and installed control models (`sAbs < sHid` and `sHid < sInst`) decomposes total dynamic range additively (`sInst - sAbs = (sInst - sHid) + (sHid - sAbs)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Known-by-Construction Model-State Instrument Calibration Ordering) (Python `0/0/0`, `382e47dcd2c7d863`):** exact-Q/integer verification.
