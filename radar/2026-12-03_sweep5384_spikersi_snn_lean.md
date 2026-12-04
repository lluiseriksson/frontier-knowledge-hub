# Sweep #5384 — SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design: Constructive Lean 4 Universal Event-Driven SNN Energy Dominance proving that with `nSilent >= 1` non-spiking neurons (`nFire + nSilent = nTot`) and accumulate energy `eAc <= eMac` (`1 <= eMac`), SNN dynamic energy strictly beats dense MAC energy `nFire * eAc < nTot * eMac` (`arXiv:2612.05516`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Wangcheng Tao, Zhanglu Yan, Kaiwen Tang, Weng-Fai Wong ([arXiv:2612.05516](https://arxiv.org/abs/2612.05516))
- **Contribution:** `contributions/2026-12-04_spikersi-snn-lean` (#5220)
- **Verification:** Python `0/0/0` (`1b8b1ced2e9de5d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Event-Driven SNN Energy Dominance proving that with `nSilent >= 1` non-spiking neurons (`nFire + nSilent = nTot`) and accumulate energy `eAc <= eMac` (`1 <= eMac`), SNN dynamic energy strictly beats dense MAC energy `nFire * eAc < nTot * eMac` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SpikeRSI Spiking Neural Network Event-Driven Synaptic Energy Bound) (`0/0/0`):** exact arithmetic audit (`1b8b1ced2e9de5d1`).
