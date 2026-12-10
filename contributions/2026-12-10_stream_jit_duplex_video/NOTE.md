# StreamJIT: Duplex inference for Timely Proactive Video Interaction (`arXiv:2612.15490`)

- **Cycle:** `#3357` | **Contrib:** `#25942` | **Sweep:** `#28928`
- **Opportunity ID:** `OPP-2026-12-10-28833`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_stream_jit_duplex_video.py`](./verify_stream_jit_duplex_video.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac10e93208e1cefea1ce0175f92852c8e8cace5833be8f6a9a81a2f67e7cfc3e`
- **Lean 4.36.0 Module:** [`StreamJitDuplexVideo.lean`](./StreamJitDuplexVideo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies duplex remaining latency drop l_t^remain = max(0, c_t - d_t) < c_t (eq:remaining_latency), forward sequence supervision DP alpha_3(2) = 3/8 (eq:matching_window, eq:sequence_recurrence), and exact Request Fulfillment Rate RFR = 3/5 (eq:rfr).

- Verified 3 exact-Q streaming video interaction suites confirming critical-path latency drop, window-gated DP forward probabilities, and exact RFR evaluation
- Formalized 20 Init-only Lean 4.36.0 theorems including remaining_latency_le_baseline, dp_transition_mass_conservation, and no_event_zero_trigger (ALL_ZERO_BAD)
