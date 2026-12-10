# Pilot-Aided SOP Transient Tracking Improvement in Coherent Optical Modems (`arXiv:2612.09106`)

- **Cycle:** `#3072` | **Contrib:** `#24587` | **Sweep:** `#27308`
- **Opportunity ID:** `OPP-2026-12-10-27213`
- **Domain:** `Signal Processing (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_coherent_optical_sop.py`](./verify_coherent_optical_sop.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cbc10f5463a16c8e2b5078801e98e2889bcbdb5d91e6e9a9397d23b72056051b`
- **Lean 4.36.0 Module:** [`CoherentOpticalSOP.lean`](./CoherentOpticalSOP.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 2x2 Jones matrix recovery via noiseless QPSK pilot normal equations eq_ffeq:H_est, frame pilot+data linearity eq_ffeq:sys_model_dft, and normalized comb weight sum eq:W_s.

- Verified 3 exact-Q optical polarization tracking suites confirming orthogonal Jones recovery, pilot+data residual separation, and 7-tone comb unit weight normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including sop_rotation_preserves_norm, dual_pol_linear_split, and jones_unitary_det_check (ALL_ZERO_BAD)
