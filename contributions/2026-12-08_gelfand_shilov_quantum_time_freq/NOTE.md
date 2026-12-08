# Gelfand-Shilov Operators and Quantum Time-Frequency Analysis (`arXiv:2612.11307`)

- **Cycle:** `#1854` | **Contrib:** `#18365` | **Sweep:** `#19861`
- **Opportunity ID:** `OPP-2026-12-08-19891`
- **Domain:** `Functional Analysis & Time-Frequency Theory (math.FA)`
- **Python Verifier (`-W error`):** [`verify_gelfand_shilov_quantum_time_freq.py`](./verify_gelfand_shilov_quantum_time_freq.py) — `CHECKS=105`, `OVERALL: ALL PASS`, `CERT_SHA256=7d74c28a630915a655bfed4356b745c48e21a492af8cbd199e4a25a17cbd57c6`
- **Lean 4.36.0 Module:** [`lean/GelfandShilovQuantumTimeFreq.lean`](./lean/GelfandShilovQuantumTimeFreq.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes sharp STFT and Q_ST exponential decay transfer laws delta=eps/4 (s=1/2), delta < 2^{1-3/(2s)} eps (1/2<s<1), delta < 2^{-1/(2s)} eps (s>=1) under s+r >= 1.

- Verified exact Q Gelfand-Shilov threshold pairs s+r >= 1, continuous regime exponent crossover at s=1 (-1/2), strict regime comparison, and factorial sub-multiplicativity
- Formalized 20 Init-only Lean 4.36.0 theorems for symmetric s>=1/2 threshold bounds, STFT quarter-decay scaling, and regime-B exponent monotonicity (ALL_ZERO_BAD)
