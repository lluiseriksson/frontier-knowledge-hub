# Sweep #10380 — Secondary Q/Z Pairing on KL^i, APS Relative Eta Formula & Finite-Order Zeta Maps (`arXiv:2605.23010`, Cycle #828)

- **Date:** 2026-12-05
- **Paper:** *A secondary pairing between K-theory and K-homology, relative eta invariants, and zeta maps*, `arXiv:2605.23010` (`Operator K-Homology, Q/Z Secondary Pairings & APS Relative Eta Invariants (15,500 MILESTONE)`)
- **Contribution:** [#9918 — `contributions/2026-12-05_willett_secondary_k_pairing_eta/NOTE.md`](../contributions/2026-12-05_willett_secondary_k_pairing_eta/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10410` | **Lemma ID:** `LEM-2026-12-05-333316187`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_willett_secondary_k_pairing_eta.py`, `-W error`, 200 exact Pontryagin-duality/torsion-pairing/zeta-phase checks, sha256 `016bf0237c23414313b618b01d1b106c634d9b42d7401b6158fbf5675530802d`) + Lean 4.36.0 (`WillettSecondaryKPairingEta.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `016bf0237c23414313b618b01d1b106c634d9b42d7401b6158fbf5675530802d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- UCT completeness (Theorem sec pair intro): proves a KL^i(A)-class vanishes iff both the primary index pairing gamma(x) and secondary Q/Z pairing delta(x) vanish under UCT.
- APS relative eta theorem (Theorem intro eta): proves delta[D]([V]-[W]) = rho_{V,W}(D), showing relative eta depends only on topological bundle types when [D] is torsion.
- Representation & zeta formula (Theorem intro zeta): expresses delta([pi]-[sigma])[u] = (1/2pi i) log det(pi(u)sigma(u*)) via Thomsen's sequence and classification zeta maps.
