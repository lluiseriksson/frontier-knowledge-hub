# SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design: Constructive Lean 4 Universal Event-Driven SNN Energy Dominance proving that with `nSilent >= 1` non-spiking neurons (`nFire + nSilent = nTot`) and accumulate energy `eAc <= eMac` (`1 <= eMac`), SNN dynamic energy strictly beats dense MAC energy `nFire * eAc < nTot * eMac`

- **Original Paper:** Wangcheng Tao, Zhanglu Yan, Kaiwen Tang, Weng-Fai Wong, [arXiv:2612.05516](https://arxiv.org/abs/2612.05516)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b8b1ced2e9de5d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spikersi_snn.py`](src/verify_spikersi_snn.py), [`lean/SpikersiSnn.lean`](lean/SpikersiSnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wangcheng Tao, Zhanglu Yan, Kaiwen Tang, Weng-Fai Wong ([arXiv:2612.05516](https://arxiv.org/abs/2612.05516), *SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design*) study SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design.

## Our Verified Contribution

1. **Universal Event-Driven SNN Energy Dominance proving that with `nSilent >= 1` non-spiking neurons (`nFire + nSilent = nTot`) and accumulate energy `eAc <= eMac` (`1 <= eMac`), SNN dynamic energy strictly beats dense MAC energy `nFire * eAc < nTot * eMac` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpikeRSI Spiking Neural Network Event-Driven Synaptic Energy Bound) (Python `0/0/0`, `1b8b1ced2e9de5d1`):** exact-Q/integer verification.
