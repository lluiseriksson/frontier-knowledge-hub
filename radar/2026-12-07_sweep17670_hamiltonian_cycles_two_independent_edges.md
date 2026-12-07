# Sweep #17670 — Hamiltonian Cycles Through 2K2 in Regular Graphs (`arXiv:2612.07207`, Cycle #1443)

- **Date:** 2026-12-07
- **Paper:** *Hamiltonian cycles through two independent edges in 2-connected regular graphs*, `arXiv:2612.07207` (`math.CO`)
- **Contribution:** [#16523 — `contributions/2026-12-07_hamiltonian_cycles_two_independent_edges/NOTE.md`](../contributions/2026-12-07_hamiltonian_cycles_two_independent_edges/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17700` | **Lemma ID:** `LEM-2026-12-07-333316802`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact 2-connected graph & extremal family exhaustive verifier (SHA-256 `f14cec1f623e5a671df00c3ef1d73fb746d0fa6f858e244fab25e610ae43cf38`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Proved every 2-connected, k-regular graph on at most 2k-2 vertices contains a Hamiltonian cycle passing through any two independent edges.
Showed the bound 2k-2 is sharp for every even k >= 4 via extremal family (k/2)K_2 join (k-1)K_1 on 2k-1 vertices.
Verified edge-contraction bipartite obstruction (k-2 vs k-1 parts) plus exhaustive 2K_2 Hamiltonicity on k=4, n=6 octahedron.
