# An efficient quantum Fourier transform over the symmetric group (`arXiv:2612.17325`)

- **Cycle:** `#3466` | **Contrib:** `#27221` | **Sweep:** `#30372`
- **Opportunity ID:** `OPP-2026-12-11-30277`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_symmetric_group_qft_amp.py`](./verify_symmetric_group_qft_amp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43c65c90faa44f7142c5fa2e319de54e92188a3bef58b1bb6bb7468eafc58b03`
- **Lean 4.36.0 Module:** [`SymmetricGroupQftAmp.lean`](./SymmetricGroupQftAmp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Plancherel dimension identities sum d_lambda^2 = m! for S_1..S_5 (1..120, eq:dimension), unique coset cycle factorization across all 24 elements of S_4 (eq:factor/eq:cycle), and exact rational 2D S_3 representation matrices satisfying Artin braid relation & Schur orthogonality (eq:schur) with n^(5/2) vs n^3 scaling.

- Verified 3 exact-Q symmetric-group QFT suites confirming S_1..S_5 Plancherel sums, exhaustive 24-element S_4 cycle factorization, and S_3 braid/Schur orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including plancherel_s5, gate_exponent_improvement_n_ge_2, and amplitude_amp_quadratic_advantage (ALL_ZERO_BAD)
