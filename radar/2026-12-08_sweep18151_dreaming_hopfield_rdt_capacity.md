# Sweep #18151 — Woodbury Spectral Contraction, Energy-Monotone Dreaming Retrieval & RDT Capacity Ladder (`arXiv:2612.07754`, Cycle #1479)

- **Date:** 2026-12-08
- **Paper:** *Capacity of dreaming Hopfield dynamics -- an RDT view*, `arXiv:2612.07754` (`cond-mat.dis-nn / cs.IT`)
- **Contribution:** [#16979 — `contributions/2026-12-08_dreaming_hopfield_rdt_capacity/NOTE.md`](../contributions/2026-12-08_dreaming_hopfield_rdt_capacity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18181` | **Lemma ID:** `LEM-2026-12-08-333316838`
- **Verification:** **CLEAN PASS** — exact Q Woodbury spectral filter, async dreaming energy drop & RDT capacity ladder verifier (SHA-256 `0bfc84909cf472f67bf5cb00cff3572726151c58d85058485a5915e4092e8915`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Woodbury push-through equates cG(t) = (1+t)G_bar^T(I+(t/n)G_bar G_bar^T)^(-1)G_bar with (1+t)(I+(t/n)G_bar^T G_bar)^(-1)G_bar^T G_bar and subvariant (1+t)G^(2).
- Every nonzero eigenvalue lambda of (1/n)G_bar^T G_bar maps under (1/n)cG(t) to phi_t(lambda) = (1+t)lambda/(1+t*lambda), monotonically contracting all eigenvalues toward 1.
- Asynchronous dreaming dynamics decreases -x^T cG(t) x and rescues correlated pattern retrieval where t=0 fails, tracking RDT capacity from 0.1379 (t=0) to 1.0595 (t=200).
