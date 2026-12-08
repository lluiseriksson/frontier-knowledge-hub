# Sweep #19242 — Resolution of Haiman's Hook Positivity, Symmetry & Unimodality Conjecture in H_n (`arXiv:2612.11330`, Cycle #1680)

- **Date:** 2026-12-08
- **Paper:** *A proof of Haiman's conjecture for hook shapes*, `arXiv:2612.11330` (`Representation Theory, Hecke Algebras & Algebraic Combinatorics (math.RT, math.CO)`)
- **Contribution:** [#17851 — `contributions/2026-12-08_haiman_hook_hecke_characters/NOTE.md`](../contributions/2026-12-08_haiman_hook_hecke_characters/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19272` | **Lemma ID:** `LEM-2026-12-08-333317039`
- **Verification:** **CLEAN PASS** — python -W error verify_haiman_hook_hecke_characters.py -> CHECKS=241/241, OVERALL: ALL PASS; lean -DwarningAsError=true HaimanHookHeckeCharacters.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `7b2647589de4ea1b1032453c50fde8329a64de9ee6661e5ba6008333bc998f48`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Z[q] Hecke algebra H_3, H_4 quadratic/braid verification alongside Examples exa:n3 and exa:n4 symmetric unimodal polynomials phi^{(3,1)}_q(K_{3214,3412,4231,4321}) and non-symmetric per-vertex functionals
Exhaustive verification of Theorem thm:orientintro acyclic orientations on all connected smooth (3412,4231-avoiding) permutations in S_4 and Proposition prop:onerow q-shift across sinks
Exact Kostka identity (k-1)s_{(k,1^b)}-(b+1)s_{(k-1,1^{b+1})} checked across all partitions mu |- n <= 7 alongside 20 constructive Lean 4.36.0 theorems
