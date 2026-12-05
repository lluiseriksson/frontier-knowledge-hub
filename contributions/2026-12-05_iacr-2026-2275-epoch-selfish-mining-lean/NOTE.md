# Defeating Time-Average Selfish Mining Across Epoch Boundaries in Nakamoto Consensus (iacr:2026/2275, Zhang): Constructive Lean 4.36.0 Hashrate Split

- **Original Source:** Ren Zhang, [iacr:2026/2275](https://eprint.iacr.org/2026/2275)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81c4acf078c50d3f`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_epoch_selfish_mine_def.py`](src/verify_epoch_selfish_mine_def.py), [`lean/EpochSelfishMineDef.lean`](lean/EpochSelfishMineDef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Ren Zhang ([iacr:2026/2275](https://eprint.iacr.org/2026/2275), *Defeating Time-Average Selfish Mining Across Epoch Boundaries in Nakamoto Consensus*) secures difficulty adjustments against cross-epoch withholding.

## Our Verified Contribution

1. **Universal Difficulty-Epoch Hashrate Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Nakamoto Honest-Majority Hashrate Audit (Python `0/0/0`, `81c4acf078c50d3f`):** exact-Q/integer verification.
