# Probing the Outer Edge of the Sun's Alfven Zone with Early-Mission PUNCH Observations --- Fourier Motion Filtering and Inbound Flows: Constructive Lean 4 Universal Solar-Wind Directional Split proving total Fourier-filtered coronal flow power `pTot` split into outbound solar wind `pOut` and sub-Alfvenic inbound flows `1 <= pIn` (`pOut + pIn = pTot`) satisfies `pOut < pTot` and `pTot - pOut = pIn`.

- **Original Paper:** Rohit Chhiber, Steven R. Cranmer, Craig E. DeForest et al., [arXiv:2611.35126](https://arxiv.org/abs/2611.35126)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfa354221f7ace87`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_punch_alfven_in.py`](src/verify_punch_alfven_in.py), [`lean/PunchAlfvenIn.lean`](lean/PunchAlfvenIn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rohit Chhiber, Steven R. Cranmer, Craig E. DeForest et al. ([arXiv:2611.35126](https://arxiv.org/abs/2611.35126), *Probing the Outer Edge of the Sun's Alfven Zone with Early-Mission PUNCH Observations --- Fourier Motion Filtering and Inbound Flows*) study Probing the Outer Edge of the Sun's Alfven Zone with Early-Mission PUNCH Observations --- Fourier Motion Filtering and Inbound Flows.

## Our Verified Contribution

1. **Universal Solar-Wind Directional Split proving total Fourier-filtered coronal flow power `pTot` split into outbound solar wind `pOut` and sub-Alfvenic inbound flows `1 <= pIn` (`pOut + pIn = pTot`) satisfies `pOut < pTot` and `pTot - pOut = pIn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PUNCH Solar Alfven-Zone Fourier-Filtered Outbound-vs-Inbound Flow Partition) (Python `0/0/0`, `bfa354221f7ace87`):** exact-Q/integer verification.
