# Sweep #19861 — Gelfand-Shilov Operators and Quantum Time-Frequency Analysis (`arXiv:2612.11307`, Cycle #1854)

- **Date:** 2026-12-08
- **Paper:** *Gelfand-Shilov Operators and Quantum Time-Frequency Analysis*, `arXiv:2612.11307` (`Functional Analysis & Time-Frequency Theory (math.FA)`)
- **Contribution:** [#18365 — `contributions/2026-12-08_gelfand_shilov_quantum_time_freq/NOTE.md`](../contributions/2026-12-08_gelfand_shilov_quantum_time_freq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19891` | **Verifier SHA-256:** `7d74c28a630915a655bfed4356b745c48e21a492af8cbd199e4a25a17cbd57c6`
- **Verification:** **CLEAN PASS** — `python -W error verify_gelfand_shilov_quantum_time_freq.py` -> `CHECKS=105`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GelfandShilovQuantumTimeFreq.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Gelfand-Shilov threshold pairs s+r >= 1, continuous regime exponent crossover at s=1 (-1/2), strict regime comparison, and factorial sub-multiplicativity
- Formalized 20 Init-only Lean 4.36.0 theorems for symmetric s>=1/2 threshold bounds, STFT quarter-decay scaling, and regime-B exponent monotonicity (ALL_ZERO_BAD)
