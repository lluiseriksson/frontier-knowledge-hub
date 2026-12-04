# HybridRSC: Compact Gated CNN-Attention Networks for Fine-Grained Road Surface Classification: Constructive Lean 4 Universal gated-fusion convex bound proving mixing CNN feature `a <= U` and attention feature `b <= U` with gate `g <= G` stays bounded by `G * U` (`g * a + (G - g) * b <= G * U`)

- **Original Paper:** Jinbo Lv, Junzhi Zhang, Chengkun He, Ruihai Ma, Dongsheng Sun, Yan Wu, [arXiv:2612.01231](https://arxiv.org/abs/2612.01231)
- **Date (UTC):** 2026-12-04T09:45:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d5a07478f741a08`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hybridrsc_road_gate.py`](src/verify_hybridrsc_road_gate.py), [`lean/HybridrscRoadGate.lean`](lean/HybridrscRoadGate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinbo Lv, Junzhi Zhang, Chengkun He, Ruihai Ma, Dongsheng Sun, Yan Wu ([arXiv:2612.01231](https://arxiv.org/abs/2612.01231), *HybridRSC: Compact Gated CNN-Attention Networks for Fine-Grained Road Surface Classification*) study HybridRSC: Compact Gated CNN-Attention Networks for Fine-Grained Road Surface Classification.

## Our Verified Contribution

1. **Universal gated-fusion convex bound proving mixing CNN feature `a <= U` and attention feature `b <= U` with gate `g <= G` stays bounded by `G * U` (`g * a + (G - g) * b <= G * U`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HybridRSC Compact Gated CNN-Attention Convex Fusion Bound) (Python `0/0/0`, `4d5a07478f741a08`):** exact-Q/integer verification.
