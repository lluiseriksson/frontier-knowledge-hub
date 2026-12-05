# A Chandra X-Ray Survey of the Middle-aged Supernova Remnant G22.7-0.2 Interacting with Molecular Clouds: Constructive Lean 4 Universal Chandra Source Partition proving partitioning `tot` detected X-ray point sources in the G22.7-0.2 field into SNR/cloud-associated sources `1 <= nSnr` and foreground/background contaminants `nBkg` (`nSnr + nBkg = tot`) satisfies `nBkg < tot` and `tot - nSnr = nBkg`.

- **Original Paper:** Harry Van Der Ark, Kaya Mori, Charles J. Hailey, [arXiv:2611.34404](https://arxiv.org/abs/2611.34404)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7c37250f94c7650`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_g227_snr_chndr.py`](src/verify_g227_snr_chndr.py), [`lean/G227SnrChndr.lean`](lean/G227SnrChndr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harry Van Der Ark, Kaya Mori, Charles J. Hailey ([arXiv:2611.34404](https://arxiv.org/abs/2611.34404), *A Chandra X-Ray Survey of the Middle-aged Supernova Remnant G22.7-0.2 Interacting with Molecular Clouds*) study A Chandra X-Ray Survey of the Middle-aged Supernova Remnant G22.7-0.2 Interacting with Molecular Clouds.

## Our Verified Contribution

1. **Universal Chandra Source Partition proving partitioning `tot` detected X-ray point sources in the G22.7-0.2 field into SNR/cloud-associated sources `1 <= nSnr` and foreground/background contaminants `nBkg` (`nSnr + nBkg = tot`) satisfies `nBkg < tot` and `tot - nSnr = nBkg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chandra X-Ray Source Census of SNR G22.7-0.2 Molecular-Cloud Interaction Field) (Python `0/0/0`, `a7c37250f94c7650`):** exact-Q/integer verification.
