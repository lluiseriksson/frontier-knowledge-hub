# Sweep #28373 — Maximum signless Laplacian spectral radius of bowtie-free graphs and characterization of extremals (`arXiv:2612.08666`, Cycle #3247)

- **Date:** 2026-12-10
- **Paper:** *Maximum signless Laplacian spectral radius of bowtie-free graphs and characterization of extremals*, `arXiv:2612.08666` (`Combinatorics (math.CO)`)
- **Contribution:** [#25502 — `contributions/2026-12-10_bowtie_free_signless_laplacian/NOTE.md`](../contributions/2026-12-10_bowtie_free_signless_laplacian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28278` | **Verifier SHA-256:** `3919ef5f4343bdfd78dfb13e42f6a55061aeea3acb8b713917ace2e4a8234da3`
- **Verification:** **CLEAN PASS** — `python -W error verify_bowtie_free_signless_laplacian.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BowtieFreeSignlessLaplacian.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial-spectral suites confirming C_4 extremal q = 4, theta(1, 2^k) eigenvalue bracketing via exact polynomial evaluation, and edge-neighborhood bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including quotient_poly_at_k_plus_3, quotient_poly_at_k_plus_4, and c4_degree_uniform_quad (ALL_ZERO_BAD)
