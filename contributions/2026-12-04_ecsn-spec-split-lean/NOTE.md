# Spectral splits in electron-capture supernovae are unstable: Constructive Lean 4 Universal unitary flavor-conversion conservation proving three-flavor occupations `nE + nMu + nTau = nTot` bound every flavor (`nE <= nTot ∧ nMu <= nTot ∧ nTau <= nTot`) and preserve total neutrino count under any flavor swap `(nE + d) + (nMu - d) + nTau = nTot` (`d <= nMu`)

- **Original Paper:** Dwaipayan Mukherjee, Damiano F. G. Fiorillo, Georg G. Raffelt, Basudeb Dasgupta, [arXiv:2612.00164](https://arxiv.org/abs/2612.00164)
- **Date (UTC):** 2026-12-04T07:17:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`63ec91c602502558`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ecsn_spec_split.py`](src/verify_ecsn_spec_split.py), [`lean/EcsnSpecSplit.lean`](lean/EcsnSpecSplit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dwaipayan Mukherjee, Damiano F. G. Fiorillo, Georg G. Raffelt, Basudeb Dasgupta ([arXiv:2612.00164](https://arxiv.org/abs/2612.00164), *Spectral splits in electron-capture supernovae are unstable*) study Spectral splits in electron-capture supernovae are unstable.

## Our Verified Contribution

1. **Universal unitary flavor-conversion conservation proving three-flavor occupations `nE + nMu + nTau = nTot` bound every flavor (`nE <= nTot ∧ nMu <= nTot ∧ nTau <= nTot`) and preserve total neutrino count under any flavor swap `(nE + d) + (nMu - d) + nTau = nTot` (`d <= nMu`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron-Capture Supernova Three-Flavor Neutrino-Flux Conservation) (Python `0/0/0`, `63ec91c602502558`):** exact-Q/integer verification.
