# Polarised Muon Decay and the Parity-Based Alternative to Invisible Axions: Constructive Lean 4 Universal Forward-Backward Parity Contrast proving forward/backward Michel electron counts `(nFwd, nBwd)` obey `min nFwd nBwd + Int.natAbs ((nFwd : Int) - (nBwd : Int)) = max nFwd nBwd`, conserving exact parity iff `nFwd = nBwd`.

- **Original Paper:** Claudio Corianò, Paul H. Frampton, [arXiv:2612.04438](https://arxiv.org/abs/2612.04438)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c49f4a44d13c35f8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pol_muon_par.py`](src/verify_pol_muon_par.py), [`lean/PolMuonPar.lean`](lean/PolMuonPar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Claudio Corianò, Paul H. Frampton ([arXiv:2612.04438](https://arxiv.org/abs/2612.04438), *Polarised Muon Decay and the Parity-Based Alternative to Invisible Axions*) study Polarised Muon Decay and the Parity-Based Alternative to Invisible Axions.

## Our Verified Contribution

1. **Universal Forward-Backward Parity Contrast proving forward/backward Michel electron counts `(nFwd, nBwd)` obey `min nFwd nBwd + Int.natAbs ((nFwd : Int) - (nBwd : Int)) = max nFwd nBwd`, conserving exact parity iff `nFwd = nBwd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polarized Muon Decay Forward-Backward Parity-Violation Asymmetry Identity) (Python `0/0/0`, `c49f4a44d13c35f8`):** exact-Q/integer verification.
