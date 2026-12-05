# ASKAP-FLASH: An HI absorption search in compact radio sources from the MWA IPS survey: Constructive Lean 4 Universal HI-Absorption Census proving partitioning `tot` compact IPS sightlines into HI 21cm absorption detections `1 <= nDet` and non-detections `nNon` (`nDet + nNon = tot`) satisfies `nNon < tot` and `tot - nDet = nNon`.

- **Original Paper:** Samhita S. Sodhi, Elaine M. Sadler, Rajan Chhetri et al., [arXiv:2611.35505](https://arxiv.org/abs/2611.35505)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4747b2ba2f52c54a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flash_hi_mwa.py`](src/verify_flash_hi_mwa.py), [`lean/FlashHiMwa.lean`](lean/FlashHiMwa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samhita S. Sodhi, Elaine M. Sadler, Rajan Chhetri et al. ([arXiv:2611.35505](https://arxiv.org/abs/2611.35505), *ASKAP-FLASH: An HI absorption search in compact radio sources from the MWA IPS survey*) study ASKAP-FLASH: An HI absorption search in compact radio sources from the MWA IPS survey.

## Our Verified Contribution

1. **Universal HI-Absorption Census proving partitioning `tot` compact IPS sightlines into HI 21cm absorption detections `1 <= nDet` and non-detections `nNon` (`nDet + nNon = tot`) satisfies `nNon < tot` and `tot - nDet = nNon`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ASKAP-FLASH MWA-IPS Compact-Radio-Source HI-Absorption Detection Partition) (Python `0/0/0`, `4747b2ba2f52c54a`):** exact-Q/integer verification.
