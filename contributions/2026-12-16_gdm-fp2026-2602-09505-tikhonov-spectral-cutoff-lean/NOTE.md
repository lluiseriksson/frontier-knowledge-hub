# formal-papers-2026: Interpolating Between Tikhonov Regularization and Spectral Cutoff (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Caroe-Karamehmedovic-Marechal), [github:google-deepmind/formal-papers-2026/2602.09505](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09505)
- **Date (UTC):** 2026-12-17T03:37:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f46747bf4ce1794`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_tikhonov_spectral_cutoff.py`](src/verify_gdm_tikhonov_spectral_cutoff.py), [`lean/GdmTikhonovSpectralCutoff.lean`](lean/GdmTikhonovSpectralCutoff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09505](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09505)) formalizes Caroe, Karamehmedovic, and Marechal's interpolation between Tikhonov regularization and spectral cutoff in Lean 4.

## Our Verified Contribution

1. **Universal Spectral-Filter Regularization Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Tikhonov Spectral Cutoff Audit (Python `0/0/0`, `7f46747bf4ce1794`):** exact rational/integer audit.
