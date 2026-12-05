# Drilling for the Radio Neutrino Observatory in Greenland (RNO-G): field performance of BigRAID: Constructive Lean 4 Universal Borehole Depth Accounting proving partitioning nominal borehole depth `dTgt` into achieved BigRAID drilled depth `dAch` and remaining margin `1 <= dRem` (`dAch + dRem = dTgt`) satisfies `dAch < dTgt` and `dTgt - dAch = dRem`.

- **Original Paper:** Jason Chan, Mirko Kugelmeier, Delia Tosi et al., [arXiv:2611.34772](https://arxiv.org/abs/2611.34772)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c8cb7e8ebd6a4b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rnog_bigraid_dr.py`](src/verify_rnog_bigraid_dr.py), [`lean/RnogBigraidDr.lean`](lean/RnogBigraidDr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jason Chan, Mirko Kugelmeier, Delia Tosi et al. ([arXiv:2611.34772](https://arxiv.org/abs/2611.34772), *Drilling for the Radio Neutrino Observatory in Greenland (RNO-G): field performance of BigRAID*) study Drilling for the Radio Neutrino Observatory in Greenland (RNO-G): field performance of BigRAID.

## Our Verified Contribution

1. **Universal Borehole Depth Accounting proving partitioning nominal borehole depth `dTgt` into achieved BigRAID drilled depth `dAch` and remaining margin `1 <= dRem` (`dAch + dRem = dTgt`) satisfies `dAch < dTgt` and `dTgt - dAch = dRem`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RNO-G BigRAID Greenland Ice-Borehole Depth-Completion Partition) (Python `0/0/0`, `0c8cb7e8ebd6a4b7`):** exact-Q/integer verification.
