# Clouds as near-horizon backgrounds in the radio detection of air showers: Constructive Lean 4 Universal Radio-Trigger Triage proving partitioning `tot` near-horizon radio triggers into cloud-discharge background pulses `nCld` and genuine air-shower cosmic-ray events `1 <= nCr` (`nCld + nCr = tot`) satisfies `nCld < tot` and `tot - nCld = nCr`.

- **Original Paper:** Enrique Huesca Santiago, Giulia Cantarini, Anna Nelles, [arXiv:2611.34399](https://arxiv.org/abs/2611.34399)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d6597965cb8d61e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cloud_airsh_bg.py`](src/verify_cloud_airsh_bg.py), [`lean/CloudAirshBg.lean`](lean/CloudAirshBg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enrique Huesca Santiago, Giulia Cantarini, Anna Nelles ([arXiv:2611.34399](https://arxiv.org/abs/2611.34399), *Clouds as near-horizon backgrounds in the radio detection of air showers*) study Clouds as near-horizon backgrounds in the radio detection of air showers.

## Our Verified Contribution

1. **Universal Radio-Trigger Triage proving partitioning `tot` near-horizon radio triggers into cloud-discharge background pulses `nCld` and genuine air-shower cosmic-ray events `1 <= nCr` (`nCld + nCr = tot`) satisfies `nCld < tot` and `tot - nCld = nCr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Near-Horizon Radio Air-Shower Trigger Cloud-Background vs Cosmic-Ray Partition) (Python `0/0/0`, `1d6597965cb8d61e`):** exact-Q/integer verification.
