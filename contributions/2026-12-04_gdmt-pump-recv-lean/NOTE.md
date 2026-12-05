# Pumping Speed Requirements for GDMT Beam Receivers: Constructive Lean 4 Universal Receiver Pumping Headroom proving installed per-module pumping speed `qLoad < sCap` across `1 <= nMod` cryopump modules strictly exceeds total neutral-beam gas load `nMod * qLoad < nMod * sCap` with exact reserve `nMod * (sCap - qLoad)`.

- **Original Paper:** N. S. Sharov, S. V. Polosatkin, [arXiv:2612.06083](https://arxiv.org/abs/2612.06083)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`417ed40496ab5cd6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gdmt_pump_recv.py`](src/verify_gdmt_pump_recv.py), [`lean/GdmtPumpRecv.lean`](lean/GdmtPumpRecv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

N. S. Sharov, S. V. Polosatkin ([arXiv:2612.06083](https://arxiv.org/abs/2612.06083), *Pumping Speed Requirements for GDMT Beam Receivers*) study Pumping Speed Requirements for GDMT Beam Receivers.

## Our Verified Contribution

1. **Universal Receiver Pumping Headroom proving installed per-module pumping speed `qLoad < sCap` across `1 <= nMod` cryopump modules strictly exceeds total neutral-beam gas load `nMod * qLoad < nMod * sCap` with exact reserve `nMod * (sCap - qLoad)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GDMT Neutral-Beam Receiver Vacuum Pumping Capacity Margin) (Python `0/0/0`, `417ed40496ab5cd6`):** exact-Q/integer verification.
