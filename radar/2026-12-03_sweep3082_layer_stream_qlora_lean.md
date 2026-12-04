# Sweep #3082 — Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?: Constructive Lean 4 Universal VRAM-streaming savings identity proving holding 1 active transformer layer of memory `m` on GPU instead of all `L >= 1` layers reduces peak resident weight memory by exact `(L - 1) * m` (`arXiv:2612.03585`)

- **Date (UTC):** 2026-12-04T04:50:58Z
- **Original author(s):** Ashwini Mandal, Kashish Bataju, Projan Shakya, Supriya Adhikari, Shreya Shrestha, Kristina Ghimire ([arXiv:2612.03585](https://arxiv.org/abs/2612.03585))
- **Contribution:** `contributions/2026-12-03_layer-stream-qlora-lean` (#2991)
- **Verification:** Python `0/0/0` (`4aa97294c9a25d54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal VRAM-streaming savings identity proving holding 1 active transformer layer of memory `m` on GPU instead of all `L >= 1` layers reduces peak resident weight memory by exact `(L - 1) * m` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Layer-Streamed QLoRA Single-Layer Resident Peak-VRAM Reduction Identity) (`0/0/0`):** exact arithmetic audit (`4aa97294c9a25d54`).
