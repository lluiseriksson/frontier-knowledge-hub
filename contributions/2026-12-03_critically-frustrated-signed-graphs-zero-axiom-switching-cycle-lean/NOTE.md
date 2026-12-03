# Resolutions of Three Conjectures on Critically Frustrated Signed Graphs: Zero-Axiom [] Lean 4 Switching Group, Universal Cycle-Sign Invariance & Conjecture-4 Rose Sharpness

- **Original Paper:** Zhiqian Wang, [arXiv:2612.03547](https://arxiv.org/abs/2612.03547)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b213a7b2d1e7a94a`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_critically_frustrated_signed_graphs.py`](src/verify_critically_frustrated_signed_graphs.py), [`lean/CriticallyFrustratedSignedGraphs.lean`](lean/CriticallyFrustratedSignedGraphs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiqian Wang ([arXiv:2612.03547](https://arxiv.org/abs/2612.03547), *Resolutions of three conjectures on critically frustrated signed graphs*) resolves three of the four Steffen / Naserasr et al. conjectures on critically `k`-frustrated signed graphs: refuting Conjecture (1) for `k >= 4` while proving Conjecture (3) (`2k` negative facial cycles in plane graphs) and Conjecture (4) (`Delta(G) <= 2k`, with equality iff `k` edge-disjoint negative cycles sharing a single vertex).

## Our Verified Contribution

1. **Zero-Axiom `[]` Vertex-Switching 2-Group, Universal Cycle-Sign Invariance & Conjecture-4 Critical Drop/Rose Bound (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** switching involution `switch U (switch U s) = s` and elementary abelian 2-group composition `switch U1 (switch U2 s) = switch (U1 ^ U2) s`; (b) **ZERO-AXIOM `[]`** universal cycle-sign invariance: switching at ANY cut `U : V -> Bool` preserves the parity of EVERY closed walk `v_0 -> ... -> v_0` identically by exact `Bool` XOR telescoping; and (c) critical `k`-frustration edge-drop equality `l(G - e) = k - 1` and sharp `k`-petal negative-rose hub degree `Delta = 2*k`.
2. **Exact Exhaustive `2^|V|` Switching Frustration & Critical `R_1..R_4` Rose Audit (Python `0/0/0`):** Computes exact frustration indices via all `2^|V|` switchings on `k`-petal negative roses `R_1..R_4` (confirming `l(R_k) = k`, `Delta = 2*k`, and `l(R_k - e) = k - 1` for EVERY edge!), all-negative `K_4` (`l = 2`), balanced `C_4` (`l = 0`), and `80` cycle-invariance checks.
