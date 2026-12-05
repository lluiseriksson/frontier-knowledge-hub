# Azimuth Pointing and Momentum Management for a Lightweight High-Altitude Balloon Payload: Constructive Lean 4 Universal Momentum-Budget Conservation proving reaction-wheel angular-momentum capacity `hCap` split into active azimuth storage `hUse` and unsaturation headroom `1 <= hMar` (`hUse + hMar = hCap`) satisfies `hUse < hCap` and `hCap - hUse = hMar`.

- **Original Paper:** Yorgo Abou Haidar, James Richard Forbes, Andrew Higgins et al., [arXiv:2611.34817](https://arxiv.org/abs/2611.34817)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`148a02209ae4f958`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_balloon_az_mom.py`](src/verify_balloon_az_mom.py), [`lean/BalloonAzMom.lean`](lean/BalloonAzMom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yorgo Abou Haidar, James Richard Forbes, Andrew Higgins et al. ([arXiv:2611.34817](https://arxiv.org/abs/2611.34817), *Azimuth Pointing and Momentum Management for a Lightweight High-Altitude Balloon Payload*) study Azimuth Pointing and Momentum Management for a Lightweight High-Altitude Balloon Payload.

## Our Verified Contribution

1. **Universal Momentum-Budget Conservation proving reaction-wheel angular-momentum capacity `hCap` split into active azimuth storage `hUse` and unsaturation headroom `1 <= hMar` (`hUse + hMar = hCap`) satisfies `hUse < hCap` and `hCap - hUse = hMar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lightweight High-Altitude Balloon Reaction-Wheel Momentum Headroom Bound) (Python `0/0/0`, `148a02209ae4f958`):** exact-Q/integer verification.
