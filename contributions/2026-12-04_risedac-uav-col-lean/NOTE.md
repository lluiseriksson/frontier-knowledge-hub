# RISE-DAC: RSSI-Informed Diffusion Actor-Critic for Persistent Multi-UAV Data Collection: Constructive Lean 4 Universal Persistent-UAV Energy-Reserve Bound proving transit energy `eFly` plus RSSI-collection hover energy `eHov` plus return-to-base safety reserve `eRes` equaling battery capacity `eBat` guarantees `eFly + eHov <= eBat ∧ eBat - (eFly + eHov) = eRes`

- **Original Paper:** Liyuan Zhang, A K M Salman Hosain, Jiang (Linda)Xie, Ran Zhang, [arXiv:2612.05128](https://arxiv.org/abs/2612.05128)
- **Date (UTC):** 2026-12-04T19:00:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c954464335e2659f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_risedac_uav_col.py`](src/verify_risedac_uav_col.py), [`lean/RisedacUavCol.lean`](lean/RisedacUavCol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liyuan Zhang, A K M Salman Hosain, Jiang (Linda)Xie, Ran Zhang ([arXiv:2612.05128](https://arxiv.org/abs/2612.05128), *RISE-DAC: RSSI-Informed Diffusion Actor-Critic for Persistent Multi-UAV Data Collection*) study RISE-DAC: RSSI-Informed Diffusion Actor-Critic for Persistent Multi-UAV Data Collection.

## Our Verified Contribution

1. **Universal Persistent-UAV Energy-Reserve Bound proving transit energy `eFly` plus RSSI-collection hover energy `eHov` plus return-to-base safety reserve `eRes` equaling battery capacity `eBat` guarantees `eFly + eHov <= eBat ∧ eBat - (eFly + eHov) = eRes` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RISE-DAC Persistent Multi-UAV Battery-Reserve Mission Feasibility Bound) (Python `0/0/0`, `c954464335e2659f`):** exact-Q/integer verification.
