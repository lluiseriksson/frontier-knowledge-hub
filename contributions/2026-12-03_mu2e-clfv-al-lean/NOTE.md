# Status of the Mu2e experiment at Fermilab: Constructive Lean 4 Universal total-lepton-number conservation proving any single-flavor transfer `(lMu - d, lE + d)` with `d <= lMu` preserves total lepton number `(lMu - d) + (lE + d) = lMu + lE` while violating individual flavor whenever `1 <= d`

- **Original Paper:** Paolo Girotti, for the Mu2e Collaboration, [arXiv:2612.04125](https://arxiv.org/abs/2612.04125)
- **Date (UTC):** 2026-12-04T07:16:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17670c0f91c60fbf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mu2e_clfv_al.py`](src/verify_mu2e_clfv_al.py), [`lean/Mu2eClfvAl.lean`](lean/Mu2eClfvAl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paolo Girotti, for the Mu2e Collaboration ([arXiv:2612.04125](https://arxiv.org/abs/2612.04125), *Status of the Mu2e experiment at Fermilab*) study Status of the Mu2e experiment at Fermilab.

## Our Verified Contribution

1. **Universal total-lepton-number conservation proving any single-flavor transfer `(lMu - d, lE + d)` with `d <= lMu` preserves total lepton number `(lMu - d) + (lE + d) = lMu + lE` while violating individual flavor whenever `1 <= d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mu2e Neutrinoless Muon-to-Electron CLFV Conservation & Flavor-Violation Law) (Python `0/0/0`, `17670c0f91c60fbf`):** exact-Q/integer verification.
