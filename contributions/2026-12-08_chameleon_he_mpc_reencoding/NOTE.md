# Chameleon: Compute in HE, Re-encode via MPC for Private Transformer Inference (`arXiv:2612.11328`)

- **Cycle:** `#1867` | **Contrib:** `#18378` | **Sweep:** `#19874`
- **Opportunity ID:** `OPP-2026-12-08-19904`
- **Domain:** `Privacy-Preserving ML & Ring-LWE Cryptography (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_chameleon_he_mpc_reencoding.py`](./verify_chameleon_he_mpc_reencoding.py) — `CHECKS=17`, `OVERALL: ALL PASS`, `CERT_SHA256=8b81c4cd55ba1aac4fd57b6281f38c78e9c54397ab622b560e9facd68e3bfb2b`
- **Lean 4.36.0 Module:** [`lean/ChameleonHeMpcReencoding.lean`](./lean/ChameleonHeMpcReencoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves full-domain uniform boundary sanitization in R_q = Z_q[X]/(X^N+1), RLWE zero-encryption decryption correctness, and additive MPC re-encoding across HCMR layers.

- Verified exact modular negacyclic polynomial arithmetic over Z_q[X]/(X^N+1), RLWE zero-encryption re-masking, modular Z_q uniform bijections, and 8-layer HCMR chains
- Formalized 20 Init-only Lean 4.36.0 theorems for RLWE decryption cancellation, additive homomorphic boundary masking, and two-party secret sharing (ALL_ZERO_BAD)
