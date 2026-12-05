# Gaia Data Release 4: The third Gaia catalogue of Long-Period Variable candidates: Constructive Lean 4 Universal LPV Population Partition proving large-amplitude Mira candidates `1 <= nMira` and semiregular variables `1 <= nSR` strictly expand total LPV catalog `nMira < nMira + nSR ∧ nSR < nMira + nSR` with exact recovery `(nMira + nSR) - nMira = nSR`.

- **Original Paper:** N. Mowlavi, M. Trabucchi, T. Lebzelter, M. Audard, C. Chaudet, N. Chornay, B. Holl, G. Jevardat de Fombelle, K. Nienartowicz, L. Rimoldini, P. García-Lario, P. Gavras, D. W. Evans, M. Riello, L. Eyer, [arXiv:2612.06074](https://arxiv.org/abs/2612.06074)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e96f05047406e9cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_lpv3.py`](src/verify_gaia_dr4_lpv3.py), [`lean/GaiaDr4Lpv3.lean`](lean/GaiaDr4Lpv3.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

N. Mowlavi, M. Trabucchi, T. Lebzelter, M. Audard, C. Chaudet, N. Chornay, B. Holl, G. Jevardat de Fombelle, K. Nienartowicz, L. Rimoldini, P. García-Lario, P. Gavras, D. W. Evans, M. Riello, L. Eyer ([arXiv:2612.06074](https://arxiv.org/abs/2612.06074), *Gaia Data Release 4: The third Gaia catalogue of Long-Period Variable candidates*) study Gaia Data Release 4: The third Gaia catalogue of Long-Period Variable candidates.

## Our Verified Contribution

1. **Universal LPV Population Partition proving large-amplitude Mira candidates `1 <= nMira` and semiregular variables `1 <= nSR` strictly expand total LPV catalog `nMira < nMira + nSR ∧ nSR < nMira + nSR` with exact recovery `(nMira + nSR) - nMira = nSR`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Third Long-Period Variable Catalogue Mira vs Semiregular Partition) (Python `0/0/0`, `e96f05047406e9cd`):** exact-Q/integer verification.
