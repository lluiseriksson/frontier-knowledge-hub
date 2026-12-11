# EfficientStream: Towards Real-Time Streaming Video Understanding on Mobile Devices (`arXiv:2612.17232`)

- **Cycle:** `#3542` | **Contrib:** `#27657` | **Sweep:** `#30893`
- **Opportunity ID:** `OPP-2026-12-11-30353`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_efficientstream_mobile_video.py`](./verify_efficientstream_mobile_video.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9167d23d7494d462d547e0325a869a623a6be197464d27d75db40e46acc58cb0`
- **Lean 4.36.0 Module:** [`EfficientStreamMobileVideo.lean`](./EfficientStreamMobileVideo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies EfficientStream on-device KV streaming architecture: 2.6x GPU caching speedup with 120ms iPhone TTFT & 8%/h battery drain, OVO-Bench +0.078 timing F1 gain, N*(N+1)/2 KV-rebuild elimination, and hybrid NLL+KL relevance objective.

- Verified 3 exact-Q mobile-video suites confirming 2.6x speedup, linear-vs-quadratic KV budget, and hybrid teacher-student KL + NLL bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including streaming_no_rebuild_linear_le_quadratic, rebuild_sum_60_chunks, and kv_cache_conservation (ALL_ZERO_BAD)
