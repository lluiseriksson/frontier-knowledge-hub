# Analysis and control of valley state initialization error in silicon spin qubits (`arXiv:2612.10990`)

- **Cycle:** `#1961` | **Contrib:** `#18472` | **Sweep:** `#19968`
- **Opportunity ID:** `OPP-2026-12-08-19998`
- **Domain:** `Quantum Physics & Silicon Spin Qubits (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_silicon_spin_valley_init_error.py`](./verify_silicon_spin_valley_init_error.py) — `CHECKS=156`, `OVERALL: ALL PASS`, `CERT_SHA256=14346aaa68dd41e2b98c31c6fcedae296502b045c2a1ede355ead3c714e77d7f`
- **Lean 4.36.0 Module:** [`lean/SiliconSpinValleyInitError.lean`](./lean/SiliconSpinValleyInitError.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Models 5-state valley-orbit singlet dynamics under relative valley phase Delta_phi_v, proving t_intra^2 + t_inter^2 = t_c^2 and decoupled dark-state subspaces.

- Verified 156 exact-Q rational Pythagorean tunnel-rate conservations, 5x5 Hamiltonian trace invariants, and orthogonal dark-state decouplings
- Formalized 20 Init-only Lean 4.36.0 theorems including relValleyPhase_shift_invariant, bright_coupling_four_modes, and singlet_trace_balanced (ALL_ZERO_BAD)
