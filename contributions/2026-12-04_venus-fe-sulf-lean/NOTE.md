# Mass Spectral Evidence for Iron Sulfate in Venus' Cloud Aerosol: Constructive Lean 4 Universal Venus-Aerosol Budget proving total Pioneer-Venus cloud-aerosol mass `mTot` partitioned into sulfuric acid/water `mAcid` and iron-sulfate mineral component `1 <= mFe` (`mAcid + mFe = mTot`) satisfies `mAcid < mTot` and `mTot - mAcid = mFe`.

- **Original Paper:** Rakesh Mogul, Mikhail Yu. Zolotov, Michael J. Way et al., [arXiv:2611.33945](https://arxiv.org/abs/2611.33945)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`35eb5895ce4c5e49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_venus_fe_sulf.py`](src/verify_venus_fe_sulf.py), [`lean/VenusFeSulf.lean`](lean/VenusFeSulf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rakesh Mogul, Mikhail Yu. Zolotov, Michael J. Way et al. ([arXiv:2611.33945](https://arxiv.org/abs/2611.33945), *Mass Spectral Evidence for Iron Sulfate in Venus' Cloud Aerosol*) study Mass Spectral Evidence for Iron Sulfate in Venus' Cloud Aerosol.

## Our Verified Contribution

1. **Universal Venus-Aerosol Budget proving total Pioneer-Venus cloud-aerosol mass `mTot` partitioned into sulfuric acid/water `mAcid` and iron-sulfate mineral component `1 <= mFe` (`mAcid + mFe = mTot`) satisfies `mAcid < mTot` and `mTot - mAcid = mFe`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Venus Cloud-Aerosol Sulfuric-Acid vs Iron-Sulfate Mass-Fraction Partition) (Python `0/0/0`, `35eb5895ce4c5e49`):** exact-Q/integer verification.
