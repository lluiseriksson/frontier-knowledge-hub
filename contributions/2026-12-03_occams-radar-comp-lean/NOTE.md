# Occam's Radar: Relaxed Spectral Point Clouds for Unified Radar Perception: Constructive Lean 4 Universal spectral-sparsity conservation proving representing a dense radar range-azimuth-Doppler tensor `V = R * A * D` by `k <= V` relaxed spectral points eliminates exact `V - k` empty cells (`k + (V - k) = V`)

- **Original Paper:** Hamza Alsharif, Gijs Dubbelman, [arXiv:2612.03962](https://arxiv.org/abs/2612.03962)
- **Date (UTC):** 2026-12-04T04:50:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8dd38b17832222f7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_occams_radar_comp.py`](src/verify_occams_radar_comp.py), [`lean/OccamsRadarComp.lean`](lean/OccamsRadarComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hamza Alsharif, Gijs Dubbelman ([arXiv:2612.03962](https://arxiv.org/abs/2612.03962), *Occam's Radar: Relaxed Spectral Point Clouds for Unified Radar Perception*) study Occam's Radar: Relaxed Spectral Point Clouds for Unified Radar Perception.

## Our Verified Contribution

1. **Universal spectral-sparsity conservation proving representing a dense radar range-azimuth-Doppler tensor `V = R * A * D` by `k <= V` relaxed spectral points eliminates exact `V - k` empty cells (`k + (V - k) = V`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Occam's Radar Relaxed Spectral Point-Cloud Tensor-Compression Bound) (Python `0/0/0`, `8dd38b17832222f7`):** exact-Q/integer verification.
