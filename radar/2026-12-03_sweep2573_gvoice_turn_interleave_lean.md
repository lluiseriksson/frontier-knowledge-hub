# Sweep #2573 — Gvoice-Turn: Unified Streaming ASR and Word-Level Turn Detection with Interleaved Audio-Text LLMs: Constructive Lean 4 Universal turn-latency savings theorem proving word-level turn detection (`dWord < dVad`) strictly reduces full-duplex response latency by exact `dVad - dWord` over VAD silence timeouts (`arXiv:2612.01745`)

- **Date (UTC):** 2026-12-04T02:34:13Z
- **Original author(s):** Hang Shao, Jingyong Hou, Yuanbo Fang, Fei Jiang, Dong Yang ([arXiv:2612.01745](https://arxiv.org/abs/2612.01745))
- **Contribution:** `contributions/2026-12-03_gvoice-turn-interleave-lean` (#2498)
- **Verification:** Python `0/0/0` (`bef4510285ebd5d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal turn-latency savings theorem proving word-level turn detection (`dWord < dVad`) strictly reduces full-duplex response latency by exact `dVad - dWord` over VAD silence timeouts (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gvoice-Turn Word-Level Streaming Turn-Detection Latency Bound) (`0/0/0`):** exact arithmetic audit (`bef4510285ebd5d2`).
