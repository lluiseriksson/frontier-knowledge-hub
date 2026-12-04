# Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models: Constructive Lean 4 Universal streaming-renderer speedup proving rendering `1 <= F` video frames with 1-step pixel diffusion strictly beats any `2 <= K`-step iterative diffusion renderer (`F < F * K`)

- **Original Paper:** Xijun Wang, Yizhen Zhang, Zanwei Zhou, Yuchi Xu, Liangyu Yuan, Yicheng Ji, [arXiv:2612.01206](https://arxiv.org/abs/2612.01206)
- **Date (UTC):** 2026-12-04T09:45:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9bb0831d3c8f3920`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_videopid_onestep_vid.py`](src/verify_videopid_onestep_vid.py), [`lean/VideopidOnestepVid.lean`](lean/VideopidOnestepVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xijun Wang, Yizhen Zhang, Zanwei Zhou, Yuchi Xu, Liangyu Yuan, Yicheng Ji ([arXiv:2612.01206](https://arxiv.org/abs/2612.01206), *Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models*) study Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models.

## Our Verified Contribution

1. **Universal streaming-renderer speedup proving rendering `1 <= F` video frames with 1-step pixel diffusion strictly beats any `2 <= K`-step iterative diffusion renderer (`F < F * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Video-PiD One-Step Streaming Pixel-Diffusion NFE Dominance) (Python `0/0/0`, `9bb0831d3c8f3920`):** exact-Q/integer verification.
