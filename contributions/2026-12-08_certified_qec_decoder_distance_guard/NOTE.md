# Certified Training Removes Low-Weight Failures of Neural Quantum Error Correction Decoders (`arXiv:2612.11630`)

- **Cycle:** `#2078` | **Contrib:** `#18744` | **Sweep:** `#20530`
- **Opportunity ID:** `OPP-2026-12-08-20560`
- **Domain:** `Certified Quantum Error Correction Decoding (cs.LG, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_certified_qec_decoder_distance_guard.py`](./verify_certified_qec_decoder_distance_guard.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=fdd56732c6ac186f8663baafc50121f37ab63208efd84261134c072aafe4dad3`
- **Lean 4.36.0 Module:** [`lean/CertifiedQecDecoderDistanceGuard.lean`](./lean/CertifiedQecDecoderDistanceGuard.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies odd-distance unique syndrome recovery for weights <= t=(d-1)/2, cap d_eff <= t+1, and guarded failure-spectrum F_w(w)=0 elimination.

- Verified 4 exact combinatorial syndrome LUT checks across d in {3, 5, 7} proving F_w(w)=0 for w<=t and d_eff=t+1 restoration
- Formalized 20 Init-only Lean 4.36.0 theorems including sum_two_faults_lt_oddDist, guardedFail_zero_low, and two_effCap_gt_oddDist (ALL_ZERO_BAD)
