# Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid: Constructive Lean 4 Universal Hybrid KV-Cache Reduction proving converting `lM2 >= 1` layers of an `lTot`-layer Transformer (`lGqa + lM2 = lTot`) into constant-state Mamba2 blocks strictly lowers KV-bearing layers `lGqa < lTot` and scales KV footprint `lGqa * kvPer < lTot * kvPer` for `kvPer >= 1`

- **Original Paper:** Chaoquan Lin, Peixiang Tan, Yihua Yu, Meiqing Zhang, [arXiv:2612.04818](https://arxiv.org/abs/2612.04818)
- **Date (UTC):** 2026-12-04T18:59:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4b076587ec2f46ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hybrid_recast_m2.py`](src/verify_hybrid_recast_m2.py), [`lean/HybridRecastM2.lean`](lean/HybridRecastM2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaoquan Lin, Peixiang Tan, Yihua Yu, Meiqing Zhang ([arXiv:2612.04818](https://arxiv.org/abs/2612.04818), *Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid*) study Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid.

## Our Verified Contribution

1. **Universal Hybrid KV-Cache Reduction proving converting `lM2 >= 1` layers of an `lTot`-layer Transformer (`lGqa + lM2 = lTot`) into constant-state Mamba2 blocks strictly lowers KV-bearing layers `lGqa < lTot` and scales KV footprint `lGqa * kvPer < lTot * kvPer` for `kvPer >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hybrid-Recast Qwen3-to-GQA-Mamba2 KV-Cache Layer Reduction Bound) (Python `0/0/0`, `4b076587ec2f46ae`):** exact-Q/integer verification.
