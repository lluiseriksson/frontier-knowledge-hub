# Sweep #19968 — Analysis and control of valley state initialization error in silicon spin qubits (`arXiv:2612.10990`, Cycle #1961)

- **Date:** 2026-12-08
- **Paper:** *Analysis and control of valley state initialization error in silicon spin qubits*, `arXiv:2612.10990` (`Quantum Physics & Silicon Spin Qubits (quant-ph)`)
- **Contribution:** [#18472 — `contributions/2026-12-08_silicon_spin_valley_init_error/NOTE.md`](../contributions/2026-12-08_silicon_spin_valley_init_error/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19998` | **Verifier SHA-256:** `14346aaa68dd41e2b98c31c6fcedae296502b045c2a1ede355ead3c714e77d7f`
- **Verification:** **CLEAN PASS** — `python -W error verify_silicon_spin_valley_init_error.py` -> `CHECKS=156`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SiliconSpinValleyInitError.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 156 exact-Q rational Pythagorean tunnel-rate conservations, 5x5 Hamiltonian trace invariants, and orthogonal dark-state decouplings
- Formalized 20 Init-only Lean 4.36.0 theorems including relValleyPhase_shift_invariant, bright_coupling_four_modes, and singlet_trace_balanced (ALL_ZERO_BAD)
