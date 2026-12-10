# Sweep #27285 — Bit Flips in Edge AI: Effects of Quantization, Kernels, and Accelerators on Neural Network Fault Behavior (`arXiv:2612.09186`, Cycle #3049)

- **Date:** 2026-12-10
- **Paper:** *Bit Flips in Edge AI: Effects of Quantization, Kernels, and Accelerators on Neural Network Fault Behavior*, `arXiv:2612.09186` (`Machine Learning & Hardware Architecture (cs.LG; cs.AR)`)
- **Contribution:** [#24564 — `contributions/2026-12-10_edge_ai_bitflips/NOTE.md`](../contributions/2026-12-10_edge_ai_bitflips/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27190` | **Verifier SHA-256:** `ad1211ae2d2407f4b340e258f2e4448786955ae1737bada59a0e00f777d91776`
- **Verification:** **CLEAN PASS** — `python -W error verify_edge_ai_bitflips.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EdgeAIBitFlips.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hardware fault suites covering covariance sensitivity decompositions, beta-weighted splits, and 8-bit quantization thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including mem_ten_cov_two_tensors, smem_le_sten_split_cleared, and bitflip_kstar_monotone (ALL_ZERO_BAD)
