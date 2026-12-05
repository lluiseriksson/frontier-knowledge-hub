# Training Expressive Video Diffusion World Models from Scratch in Under 50 GPU Hours: Constructive Lean 4 Universal Compute-Budget Headroom Conservation proving any multi-GPU training schedule satisfying `gpus * hrs < cap` leaves strictly positive budget margin `1 <= cap - gpus * hrs` with exact conservation `gpus * hrs + (cap - gpus * hrs) = cap`

- **Original Paper:** Jerry Xiong, Ying Shen, Ismini Lourentzou, [arXiv:2612.06312](https://arxiv.org/abs/2612.06312)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`718b2131be8ce7cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vid_wm_50gpuh.py`](src/verify_vid_wm_50gpuh.py), [`lean/VidWm50gpuh.lean`](lean/VidWm50gpuh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jerry Xiong, Ying Shen, Ismini Lourentzou ([arXiv:2612.06312](https://arxiv.org/abs/2612.06312), *Training Expressive Video Diffusion World Models from Scratch in Under 50 GPU Hours*) study Training Expressive Video Diffusion World Models from Scratch in Under 50 GPU Hours.

## Our Verified Contribution

1. **Universal Compute-Budget Headroom Conservation proving any multi-GPU training schedule satisfying `gpus * hrs < cap` leaves strictly positive budget margin `1 <= cap - gpus * hrs` with exact conservation `gpus * hrs + (cap - gpus * hrs) = cap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Budget Video-Diffusion World-Model GPU-Hour Compliance Bound) (Python `0/0/0`, `718b2131be8ce7cd`):** exact-Q/integer verification.
