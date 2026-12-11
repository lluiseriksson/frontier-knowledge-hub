# Masking of quantum channels in arbitrary dimension (`arXiv:2612.17255`)

- **Cycle:** `#3521` | **Contrib:** `#27636` | **Sweep:** `#30872`
- **Opportunity ID:** `OPP-2026-12-11-30332`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_schur_channel_masking_higher_dim.py`](./verify_schur_channel_masking_higher_dim.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fc6df232de16b519c2f264e2f2839afb0c82bd7fc747ead195d763e3270044eb`
- **Lean 4.36.0 Module:** [`SchurChannelMaskingHigherDim.lean`](./SchurChannelMaskingHigherDim.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact qutrit (d = 3) unital pure-fixed-point counterexample Phi(X) = 1/2(U1 X U1^dag + U2 X U2^dag) refuting Honeycutt et al. sufficiency in d >= 3, characterizes all identity-maskable channels as Schur channels, and verifies SSA entropy equality S(Phi(I/d)) = log d.

- Verified 3 exact-Q quantum-channel suites confirming U1/U2 noncommuting qutrit counterexample & off-diagonal swap |2><3| -> (-|2><3|+|3><2|)/2 and Schur traces
- Formalized 20 Init-only Lean 4.36.0 theorems including ssa_sandwich_equality, cond_mutual_info_chain, and counterexample_dimension_three (ALL_ZERO_BAD)
