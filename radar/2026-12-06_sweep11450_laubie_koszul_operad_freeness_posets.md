# Sweep #11450 — Homological Freeness Criterion for Koszul Operads and Cohen-Macaulay Posets (`arXiv:2510.23547`, Cycle #1008)

- **Date:** 2026-12-06
- **Paper:** *Homological freeness criterion for operadic modules and application to Cohen-Macaulayness of posets*, `arXiv:2510.23547` (`Algebraic Operads, Koszul Duality & Poset Homology`)
- **Contribution:** [#10788 — `contributions/2026-12-06_laubie_koszul_operad_freeness_posets/NOTE.md`](../contributions/2026-12-06_laubie_koszul_operad_freeness_posets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11480` | **Lemma ID:** `LEM-2026-12-06-333316367`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_laubie_koszul_operad_freeness_posets.py`, `-W error`, exact Koszul duality EGF Com/Lie, Ass/Ass, Perm/PreLie & Mag Catalan checks) + Lean 4.36.0 (`LaubieKoszulOperadFreenessPosets.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2527e1a212c136c1e2a2e45b7e8a2172cb4b89b2966a19f468c5196a7c1b7693`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Reversed Koszul Cobar Freeness Criterion (Theorem 1.1): characterizes freeness of Q over P via diagonal concentration of Omega(P^!, Q^!, 1) while extracting free generators.
- Decorated Partition Posets (Theorems 1.2-1.4): proves Cohen-Macaulayness of Com_2 and ComTriAss posets and identifies Pi_+^Perm and Pi_+^ComTriAss homology with T(CycLie) and Mag.
