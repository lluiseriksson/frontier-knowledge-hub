# Gandalf - Emulating the Galaxy Survey Transfer Function for Photometric Redshift Calibration: Constructive Lean 4 Universal survey-emulation speedup bound proving lower per-object emulator latency (`tEmu < tSim`) strictly accelerates forward-calibration across `1 <= N` survey galaxies (`N * tEmu < N * tSim`)

- **Original Paper:** Patrick Gebhardt, Justin Myles, Daniel Gruen, Spencer Everett, Luca Tortorelli, Silvan Fischbacher, [arXiv:2612.00497](https://arxiv.org/abs/2612.00497)
- **Date (UTC):** 2026-12-04T07:17:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d53614f925765c06`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gandalf_photoz_emu.py`](src/verify_gandalf_photoz_emu.py), [`lean/GandalfPhotozEmu.lean`](lean/GandalfPhotozEmu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patrick Gebhardt, Justin Myles, Daniel Gruen, Spencer Everett, Luca Tortorelli, Silvan Fischbacher ([arXiv:2612.00497](https://arxiv.org/abs/2612.00497), *Gandalf - Emulating the Galaxy Survey Transfer Function for Photometric Redshift Calibration*) study Gandalf - Emulating the Galaxy Survey Transfer Function for Photometric Redshift Calibration.

## Our Verified Contribution

1. **Universal survey-emulation speedup bound proving lower per-object emulator latency (`tEmu < tSim`) strictly accelerates forward-calibration across `1 <= N` survey galaxies (`N * tEmu < N * tSim`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gandalf Galaxy-Survey Transfer-Function Emulator Runtime Dominance) (Python `0/0/0`, `d53614f925765c06`):** exact-Q/integer verification.
