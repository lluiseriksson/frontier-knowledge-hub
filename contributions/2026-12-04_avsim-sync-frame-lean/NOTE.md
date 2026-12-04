# AV-Sim: a fully customizable Audio-Visual Simulator: Constructive Lean 4 Universal AV-synchronization identity proving `T` seconds of simulated video at `fps` frames/sec with `k` audio samples per frame produce exact total audio samples `(T * fps) * k = T * (fps * k)`

- **Original Paper:** Alberto Dionigi, Katerina Vinciguerra, Letizia Marchegiani, Gabriele Costante, [arXiv:2612.01479](https://arxiv.org/abs/2612.01479)
- **Date (UTC):** 2026-12-04T09:45:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89e2d5c022a2348e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_avsim_sync_frame.py`](src/verify_avsim_sync_frame.py), [`lean/AvsimSyncFrame.lean`](lean/AvsimSyncFrame.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alberto Dionigi, Katerina Vinciguerra, Letizia Marchegiani, Gabriele Costante ([arXiv:2612.01479](https://arxiv.org/abs/2612.01479), *AV-Sim: a fully customizable Audio-Visual Simulator*) study AV-Sim: a fully customizable Audio-Visual Simulator.

## Our Verified Contribution

1. **Universal AV-synchronization identity proving `T` seconds of simulated video at `fps` frames/sec with `k` audio samples per frame produce exact total audio samples `(T * fps) * k = T * (fps * k)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AV-Sim Audio-Visual Synchronized Frame-Sample Divisibility) (Python `0/0/0`, `89e2d5c022a2348e`):** exact-Q/integer verification.
