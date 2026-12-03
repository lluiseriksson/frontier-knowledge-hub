# Cross-Layer Graph-RL Uplink Routing with Decentralized Slot Leasing for UAV-UGV Meshes: Constructive Lean 4 Universal decentralized TDMA slot-leasing theorem (`Su + Sg ≤ Sf`, UAV slot `u < Su`, UGV slot `Su ≤ g < Su + Sg`)

- **Original Paper:** Kejie Ni, Jingqing Wang, Wenchi Cheng, [arXiv:2612.03287](https://arxiv.org/abs/2612.03287)
- **Date (UTC):** 2026-12-03T22:41:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`638281852ae52dfe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uav_ugv_tdma.py`](src/verify_uav_ugv_tdma.py), [`lean/UavUgvTdma.lean`](lean/UavUgvTdma.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kejie Ni, Jingqing Wang, Wenchi Cheng ([arXiv:2612.03287](https://arxiv.org/abs/2612.03287), *Cross-Layer Graph-RL Uplink Routing with Decentralized Slot Leasing for UAV-UGV Meshes*) study Cross-Layer Graph-RL Uplink Routing with Decentralized Slot Leasing for UAV-UGV Meshes.

## Our Verified Contribution

1. **Universal decentralized TDMA slot-leasing theorem (`Su + Sg ≤ Sf`, UAV slot `u < Su`, UGV slot `Su ≤ g < Su + Sg`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UAV-UGV Mesh Decentralized Slot Leasing: Collision-Free TDMA Partition) (Python `0/0/0`, `638281852ae52dfe`):** exact-Q/integer verification.
