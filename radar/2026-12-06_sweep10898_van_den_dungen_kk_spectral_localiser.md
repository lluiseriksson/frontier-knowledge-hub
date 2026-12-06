# Sweep #10898 — KK-Theoretic Spectral Flow & Signature Formula for Spectral Localisers Without Invertibility (`arXiv:2602.20961`, Cycle #901)

- **Date:** 2026-12-06
- **Paper:** *A KK-theoretic note on the spectral localiser*, `arXiv:2602.20961` (`Bivariant KK-Theory, Spectral Localisers & Non-Invertible Index Pairings`)
- **Contribution:** [#10349 — `contributions/2026-12-06_van_den_dungen_kk_spectral_localiser/NOTE.md`](../contributions/2026-12-06_van_den_dungen_kk_spectral_localiser/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10928` | **Lemma ID:** `LEM-2026-12-06-333316260`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_van_den_dungen_kk_spectral_localiser.py`, `-W error`, 904 exact rational Bunch-Parlett inertia signatures of truncated even/odd spectral localisers, sha256 `05490f28ecd978a1aa4d69bec434f4657fc504b1b8b42a71d1dd55ed94415b71`) + Lean 4.36.0 (`VanDenDungenKkSpectralLocaliser.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `05490f28ecd978a1aa4d69bec434f4657fc504b1b8b42a71d1dd55ed94415b71`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Kasparov product spectral flow (Theorems thm:even_index_pairing_spec_loc, thm:odd_index_pairing_spec_loc): computes K_j(A) x KK^j(A,C) -> Z directly via Bott periodicity as spectral flow between spectral localisers.
- Non-invertible signature formula (Theorems thm:even_pairing_spec_loc, thm:odd_pairing_spec_loc): proves [P_{>0}(H)] otimes [D] = 1/2 Sig(L^ev_{kappa,rho}(H,D)) + 1/2 Index(D_+) without assuming D is invertible.
