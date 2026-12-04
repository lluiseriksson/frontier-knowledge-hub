# Learned Fusion of Per-Pair RF Images for Object Identification in Non-Coherent ISAC Networks: Constructive Lean 4 Universal pairwise-RF scaling identity proving adding one transceiver node to an `1 <= N`-node ISAC array adds exact `2 * N` ordered Tx-Rx sensing pairs (`(N + 1) * N = N * (N - 1) + 2 * N`)

- **Original Paper:** Amir Rezaei, Andreas Kortke, Giuseppe Caire, [arXiv:2612.01454](https://arxiv.org/abs/2612.01454)
- **Date (UTC):** 2026-12-04T07:17:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2cd4c2586ecc1973`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_isac_rf_fusion.py`](src/verify_isac_rf_fusion.py), [`lean/IsacRfFusion.lean`](lean/IsacRfFusion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amir Rezaei, Andreas Kortke, Giuseppe Caire ([arXiv:2612.01454](https://arxiv.org/abs/2612.01454), *Learned Fusion of Per-Pair RF Images for Object Identification in Non-Coherent ISAC Networks*) study Learned Fusion of Per-Pair RF Images for Object Identification in Non-Coherent ISAC Networks.

## Our Verified Contribution

1. **Universal pairwise-RF scaling identity proving adding one transceiver node to an `1 <= N`-node ISAC array adds exact `2 * N` ordered Tx-Rx sensing pairs (`(N + 1) * N = N * (N - 1) + 2 * N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Coherent ISAC Per-Pair RF-Image Quadratic Transceiver Scaling) (Python `0/0/0`, `2cd4c2586ecc1973`):** exact-Q/integer verification.
