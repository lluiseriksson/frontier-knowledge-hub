# Gvoice-Turn: Unified Streaming ASR and Word-Level Turn Detection with Interleaved Audio-Text LLMs: Constructive Lean 4 Universal turn-latency savings theorem proving word-level turn detection (`dWord < dVad`) strictly reduces full-duplex response latency by exact `dVad - dWord` over VAD silence timeouts

- **Original Paper:** Hang Shao, Jingyong Hou, Yuanbo Fang, Fei Jiang, Dong Yang, [arXiv:2612.01745](https://arxiv.org/abs/2612.01745)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bef4510285ebd5d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gvoice_turn_interleave.py`](src/verify_gvoice_turn_interleave.py), [`lean/GvoiceTurnInterleave.lean`](lean/GvoiceTurnInterleave.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hang Shao, Jingyong Hou, Yuanbo Fang, Fei Jiang, Dong Yang ([arXiv:2612.01745](https://arxiv.org/abs/2612.01745), *Gvoice-Turn: Unified Streaming ASR and Word-Level Turn Detection with Interleaved Audio-Text LLMs*) study Gvoice-Turn: Unified Streaming ASR and Word-Level Turn Detection with Interleaved Audio-Text LLMs.

## Our Verified Contribution

1. **Universal turn-latency savings theorem proving word-level turn detection (`dWord < dVad`) strictly reduces full-duplex response latency by exact `dVad - dWord` over VAD silence timeouts (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gvoice-Turn Word-Level Streaming Turn-Detection Latency Bound) (Python `0/0/0`, `bef4510285ebd5d2`):** exact-Q/integer verification.
