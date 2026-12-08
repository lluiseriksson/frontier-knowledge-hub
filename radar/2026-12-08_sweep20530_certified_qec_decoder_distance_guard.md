# Sweep #20530 — Certified Training Removes Low-Weight Failures of Neural Quantum Error Correction Decoders (`arXiv:2612.11630`, Cycle #2078)

- **Date:** 2026-12-08
- **Paper:** *Certified Training Removes Low-Weight Failures of Neural Quantum Error Correction Decoders*, `arXiv:2612.11630` (`Certified Quantum Error Correction Decoding (cs.LG, quant-ph)`)
- **Contribution:** [#18744 — `contributions/2026-12-08_certified_qec_decoder_distance_guard/NOTE.md`](../contributions/2026-12-08_certified_qec_decoder_distance_guard/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20560` | **Verifier SHA-256:** `fdd56732c6ac186f8663baafc50121f37ab63208efd84261134c072aafe4dad3`
- **Verification:** **CLEAN PASS** — `python -W error verify_certified_qec_decoder_distance_guard.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CertifiedQecDecoderDistanceGuard.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact combinatorial syndrome LUT checks across d in {3, 5, 7} proving F_w(w)=0 for w<=t and d_eff=t+1 restoration
- Formalized 20 Init-only Lean 4.36.0 theorems including sum_two_faults_lt_oddDist, guardedFail_zero_low, and two_effCap_gt_oddDist (ALL_ZERO_BAD)
