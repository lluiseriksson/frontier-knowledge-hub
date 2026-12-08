# Sweep #18150 — Half-Integer QUBO Residual Anomaly, Contiguity-Free Size-2 Reduction & Domain-Wall Thresholds (`arXiv:2612.07835`, Cycle #1478)

- **Date:** 2026-12-08
- **Paper:** *A Large-Scale Study of Encoding, Embedding, and Annealing Strategies for Aircraft Container Loading on D-Wave Systems*, `arXiv:2612.07835` (`quant-ph`)
- **Contribution:** [#16978 — `contributions/2026-12-08_qubo_uld_domain_wall_annealing/NOTE.md`](../contributions/2026-12-08_qubo_uld_domain_wall_annealing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18180` | **Lemma ID:** `LEM-2026-12-08-333316837`
- **Verification:** **CLEAN PASS** — exact Q H_Full vs H_Half energy spectra, 3*n2 qubit savings & domain-wall gap verifier (SHA-256 `d1b97563e0855959ed98254cd793c314e90803b79621c18e953beb23726f9788`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Slack QUBO H_Full assigns identical 1/4 residual to valid half-full (1/2) and invalid overfilled (3/2) bays; H_Half zeroes {0,1,2} counts while gapping count 3 to +1.
- Front-bay encoding of size-2 ULDs drops 3*n2 variables/ancillas from (n+1)L+2*n2 to sum_i(L-delta_{2,s_i})+L and eliminates H_Size2 contiguity slacks.
- Domain-wall embedding x_{ij} = y_{i,j+1} - y_{ij} requires lambda_DW > lambda_C generally and lambda_DW > 4*lambda_C to prevent cooperative size-2/half-size walls.
