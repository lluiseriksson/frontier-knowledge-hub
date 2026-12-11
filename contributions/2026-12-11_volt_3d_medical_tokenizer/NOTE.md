# VOLT: 3D Medical Foundation Model for Volumetric Latent Tokenization (`arXiv:2612.17316`)

- **Cycle:** `#3473` | **Contrib:** `#27228` | **Sweep:** `#30379`
- **Opportunity ID:** `OPP-2026-12-11-30284`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_volt_3d_medical_tokenizer.py`](./verify_volt_3d_medical_tokenizer.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6103655549ffdfce864728f122f026f651145b2976e73ed892f8d6e4e1d4de3c`
- **Lean 4.36.0 Module:** [`Volt3dMedicalTokenizer.lean`](./Volt3dMedicalTokenizer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Stage-1 vs Stage-2 VOLT objective delta alpha(L_sem - L_shuf) + gamma L_PCM & depth-shuffle voxel conservation, ABSQ binary vector constant sphere radius ||v||^2 = dim on {-1,+1}^d, and +4.19 dB PSNR, +6.30 BTCV Dice, -2.47 HD95, +1.47 VQA, +1.65 BLEU gains.

- Verified 3 exact-Q medical-tokenization suites confirming two-stage loss decomposition, ABSQ spherical constant-radius quantization, and 5 clinical metric margins
- Formalized 20 Init-only Lean 4.36.0 theorems including stage2_minus_stage1_gap, absq_four_dim_constant_norm, and psnr_gain_exceeds_4db (ALL_ZERO_BAD)
