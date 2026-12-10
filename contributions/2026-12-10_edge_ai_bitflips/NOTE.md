# Bit Flips in Edge AI: Effects of Quantization, Kernels, and Accelerators on Neural Network Fault Behavior (`arXiv:2612.09186`)

- **Cycle:** `#3049` | **Contrib:** `#24564` | **Sweep:** `#27285`
- **Opportunity ID:** `OPP-2026-12-10-27190`
- **Domain:** `Machine Learning & Hardware Architecture (cs.LG; cs.AR)`
- **Python Verifier (`-W error`):** [`verify_edge_ai_bitflips.py`](./verify_edge_ai_bitflips.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ad1211ae2d2407f4b340e258f2e4448786955ae1737bada59a0e00f777d91776`
- **Lean 4.36.0 Module:** [`EdgeAIBitFlips.lean`](./EdgeAIBitFlips.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact memory vs tensor sensitivity covariance identity S_mem = S_ten + Cov(|T|, s(T))/E[|T|] eq:cov, beta-weighted sensitivity ordering S_mem <= S_ten eq:split, and quantization dynamic-range threshold 2^k >= 255*sig_out/(sig_in*sig_w) eq:kstar.

- Verified 3 exact-Q hardware fault suites covering covariance sensitivity decompositions, beta-weighted splits, and 8-bit quantization thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including mem_ten_cov_two_tensors, smem_le_sten_split_cleared, and bitflip_kstar_monotone (ALL_ZERO_BAD)
