# Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?: Constructive Lean 4 Universal VRAM-streaming savings identity proving holding 1 active transformer layer of memory `m` on GPU instead of all `L >= 1` layers reduces peak resident weight memory by exact `(L - 1) * m`

- **Original Paper:** Ashwini Mandal, Kashish Bataju, Projan Shakya, Supriya Adhikari, Shreya Shrestha, Kristina Ghimire, [arXiv:2612.03585](https://arxiv.org/abs/2612.03585)
- **Date (UTC):** 2026-12-04T04:50:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4aa97294c9a25d54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_layer_stream_qlora.py`](src/verify_layer_stream_qlora.py), [`lean/LayerStreamQlora.lean`](lean/LayerStreamQlora.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ashwini Mandal, Kashish Bataju, Projan Shakya, Supriya Adhikari, Shreya Shrestha, Kristina Ghimire ([arXiv:2612.03585](https://arxiv.org/abs/2612.03585), *Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?*) study Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?.

## Our Verified Contribution

1. **Universal VRAM-streaming savings identity proving holding 1 active transformer layer of memory `m` on GPU instead of all `L >= 1` layers reduces peak resident weight memory by exact `(L - 1) * m` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Layer-Streamed QLoRA Single-Layer Resident Peak-VRAM Reduction Identity) (Python `0/0/0`, `4aa97294c9a25d54`):** exact-Q/integer verification.
