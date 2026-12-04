# Tracking over a Thousand Objects with Frozen SAM: Constructive Lean 4 Universal shared-encoder amortization proving encoding a frame once (`1 <= cEnc`) and decoding `2 <= N` tracked objects strictly beats per-object full encoding (`cEnc + N * cDec < N * (cEnc + cDec)`)

- **Original Paper:** Kaining Ying, Henghui Ding, [arXiv:2612.01656](https://arxiv.org/abs/2612.01656)
- **Date (UTC):** 2026-12-04T09:44:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45da0598c00ab1c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frozensam_1k_track.py`](src/verify_frozensam_1k_track.py), [`lean/Frozensam1kTrack.lean`](lean/Frozensam1kTrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaining Ying, Henghui Ding ([arXiv:2612.01656](https://arxiv.org/abs/2612.01656), *Tracking over a Thousand Objects with Frozen SAM*) study Tracking over a Thousand Objects with Frozen SAM.

## Our Verified Contribution

1. **Universal shared-encoder amortization proving encoding a frame once (`1 <= cEnc`) and decoding `2 <= N` tracked objects strictly beats per-object full encoding (`cEnc + N * cDec < N * (cEnc + cDec)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frozen-SAM Multi-Object Tracking Backbone Amortization Dominance) (Python `0/0/0`, `45da0598c00ab1c8`):** exact-Q/integer verification.
