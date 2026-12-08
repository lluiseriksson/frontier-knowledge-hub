# Cycle #2078 — Certified QEC Decoder Effective Distance Bound & Low-Weight Guard (`arXiv:2612.11630`)

- **Paper:** Kazi Mahathir Rahman, Kazi Yeasir Arafat, *Certified Training Removes Low-Weight Failures of Neural Quantum Error Correction Decoders*, [`arXiv:2612.11630`](https://arxiv.org/abs/2612.11630) (`cs.LG`, `quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_certified_qec_decoder_distance_guard.py`](./verify_certified_qec_decoder_distance_guard.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CertifiedQecDecoderDistanceGuard.lean`](./lean/CertifiedQecDecoderDistanceGuard.lean)

## Verified Core Results
1. **Odd Code Distance Correctable Radius (`lem:unique`, `prop:upper`):** Exact combinatorial verification on distance-`5` (`t=2`) and distance-`7` (`t=3`) repetition/CSS syndrome lookup tables that `|e + e'| <= 2t < d` guarantees unique logical recovery `L e = L e'` whenever `H e = H e'`, capping effective distance `d_eff <= t + 1`.
2. **Lookup Guard Theorem (`thm:guard`, `eq:spectrum`):** Exact verification that the guarded decoder eliminates all failures of weight `w <= t` (`F_w(w) = 0`), restoring strict asymptotic logical failure scaling `O(p^{t+1})` and `d_eff = t + 1`.
