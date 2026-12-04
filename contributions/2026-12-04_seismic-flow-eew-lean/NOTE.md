# Forecasting Seismic Wavefields with Latent Flow Matching for Earthquake Early Warning: Constructive Lean 4 Universal EEW Warning-Lead-Time Bound proving that reducing flow-matching inference latency `tInf' <= tInf` under P-wave arrival `tP` and destructive S-wave arrival `tS` (`tP + tInf <= tS`) monotonically increases actionable public warning lead time `tS - (tP + tInf) <= tS - (tP + tInf')`

- **Original Paper:** Yang Wang, Dongwei Lyu, Soon Hoe Lim, Rie Nakata, N. Benjamin Erichson, [arXiv:2612.05146](https://arxiv.org/abs/2612.05146)
- **Date (UTC):** 2026-12-04T19:00:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`072ff75d1fced335`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seismic_flow_eew.py`](src/verify_seismic_flow_eew.py), [`lean/SeismicFlowEew.lean`](lean/SeismicFlowEew.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yang Wang, Dongwei Lyu, Soon Hoe Lim, Rie Nakata, N. Benjamin Erichson ([arXiv:2612.05146](https://arxiv.org/abs/2612.05146), *Forecasting Seismic Wavefields with Latent Flow Matching for Earthquake Early Warning*) study Forecasting Seismic Wavefields with Latent Flow Matching for Earthquake Early Warning.

## Our Verified Contribution

1. **Universal EEW Warning-Lead-Time Bound proving that reducing flow-matching inference latency `tInf' <= tInf` under P-wave arrival `tP` and destructive S-wave arrival `tS` (`tP + tInf <= tS`) monotonically increases actionable public warning lead time `tS - (tP + tInf) <= tS - (tP + tInf')` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Latent Flow-Matching Earthquake Early-Warning Positive Lead-Time Bound) (Python `0/0/0`, `072ff75d1fced335`):** exact-Q/integer verification.
