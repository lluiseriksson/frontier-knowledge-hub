# Composable Content-Oblivious Leader Election on Eulerian Graphs: Constructive Lean 4 Universal Zero-Bridge Cut-Parity Theorem, Pulse Conservation & Zero-Axiom [] K_5/Octahedron Circuits

- **Original Paper:** Fabian Frei, Ran Gelles, Ahmed Ghazy & Alexandre Nolin, [arXiv:2612.04090](https://arxiv.org/abs/2612.04090)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38e1cdaec390ac39`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_eulerian_content_oblivious_election.py`](src/verify_eulerian_content_oblivious_election.py), [`lean/EulerianContentObliviousElection.lean`](lean/EulerianContentObliviousElection.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fabian Frei, Ran Gelles, Ahmed Ghazy, and Alexandre Nolin ([arXiv:2612.04090](https://arxiv.org/abs/2612.04090), *Composable Content-Oblivious Leader Election on Eulerian Graphs*) construct composable pulse-only asynchronous leader election protocols on Eulerian networks without pre-designated leaders.

## Our Verified Contribution

1. **Universal Eulerian Zero-Bridge (2-Edge-Connectedness) Cut-Parity Theorem, Pulse Conservation & Zero-Axiom `[]` `K_5`/Octahedron Circuits (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal Eulerian cut-parity theorem: `sumDeg(S) = 2*internal + cut` with all even degrees forces `cut % 2 = 0` and (`cut >= 1 -> cut >= 2`), certifying EVERY connected Eulerian graph is bridge-free (`2`-edge-connected); (b) **ZERO-AXIOM `[]`** universal directed-Eulerian pulse-balance conservation `sumIn = sumOut`; and (c) **ZERO-AXIOM `[]`** kernel verification of explicit closed Eulerian circuits on `K_5` (10 edges) and the octahedron `K_{2,2,2}` (12 edges).
2. **7-Graph Exhaustive Cut-Parity & Hierholzer Pulse-Balance Audit (Python `0/0/0`):** Checks ALL `2^n - 2` nontrivial cuts across `C_5, K_5`, octahedron, bowtie, `K_{2,4}, K_{4,4}, K_7`, plus exact Hierholzer circuits and bridge contrast.
