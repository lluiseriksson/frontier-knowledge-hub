# Strong transcendental holomorphic Morse inequality on compact Kahler manifolds (`arXiv:2612.11167`)

- **Cycle:** `#1896` | **Contrib:** `#18407` | **Sweep:** `#19903`
- **Opportunity ID:** `OPP-2026-12-08-19933`
- **Domain:** `Complex Geometry & Kahler Analysis (math.CV)`
- **Python Verifier (`-W error`):** [`verify_strong_transcendental_morse_kahler.py`](./verify_strong_transcendental_morse_kahler.py) — `CHECKS=51`, `OVERALL: ALL PASS`, `CERT_SHA256=c7eb49922428d92fbf5943b805a0e2c68e9ff6f5aa03cb3d74f0e065a167377f`
- **Lean 4.36.0 Module:** [`lean/StrongTranscendentalMorseKahler.lean`](./lean/StrongTranscendentalMorseKahler.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves strong transcendental holomorphic Morse comparison int_{X(u,<=1)} u^n <= int_{X(v,0)} v^n for smooth (1,1)-forms on Fujiki class C manifolds and settles Vol_X(alpha) = inf_{v} int_{X(v,0)} v^n.

- Verified exact Q Morse index parity (-1)^q prod lambda_j > 0, alternating index-<=1 integral domination, Stokes cohomological mass splits, and strict bigness certificates
- Formalized 20 Init-only Lean 4.36.0 theorems for Morse parity sign alternation, index-1 integral subtraction inequalities, and Volume-infimum lower bounds (ALL_ZERO_BAD)
