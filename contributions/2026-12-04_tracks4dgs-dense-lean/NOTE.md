# TracksTo4DGS: Feed-Forward 4D Gaussian Splatting from Dense Tracks: Constructive Lean 4 Universal 4D-Gaussian Track-Observation Expansion proving `nTracks >= 1` Gaussians tracked over `tFrames >= 2` frames yield strictly more observations than primitives (`nTracks < nTracks * tFrames`)

- **Original Paper:** Leo Segre, Yoad Tewel, Gal Chechik, Yuval Atzmon, Yoni Kasten, [arXiv:2612.00210](https://arxiv.org/abs/2612.00210)
- **Date (UTC):** 2026-12-04T12:06:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0a6de83917814d8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tracks4dgs_dense.py`](src/verify_tracks4dgs_dense.py), [`lean/Tracks4dgsDense.lean`](lean/Tracks4dgsDense.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leo Segre, Yoad Tewel, Gal Chechik, Yuval Atzmon, Yoni Kasten ([arXiv:2612.00210](https://arxiv.org/abs/2612.00210), *TracksTo4DGS: Feed-Forward 4D Gaussian Splatting from Dense Tracks*) study TracksTo4DGS: Feed-Forward 4D Gaussian Splatting from Dense Tracks.

## Our Verified Contribution

1. **Universal 4D-Gaussian Track-Observation Expansion proving `nTracks >= 1` Gaussians tracked over `tFrames >= 2` frames yield strictly more observations than primitives (`nTracks < nTracks * tFrames`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TracksTo4DGS Spatiotemporal Dense-Track Observation Bound) (Python `0/0/0`, `b0a6de83917814d8`):** exact-Q/integer verification.
