# Monotone Boolean Functions with Antichain Boundary (ABM Functions): All-Zero-Axiom [] Lean 4 Poset Characterization, Disjoint Ideal-Filter Splits & Exact n = 1..4 ABM Counts

- **Original Paper:** Endre Boros, Peter L. Erdos & Gyorgy Turan, [arXiv:2612.03877](https://arxiv.org/abs/2612.03877)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f63e045535179c9e`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_abm_antichain_boundary.py`](src/verify_abm_antichain_boundary.py), [`lean/ABMAntichainBoundary.lean`](lean/ABMAntichainBoundary.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Endre Boros, Peter L. Erdos, and Gyorgy Turan ([arXiv:2612.03877](https://arxiv.org/abs/2612.03877), *Monotone Boolean Functions with Antichain Boundary*) study monotone Boolean functions whose boundary `B(f) = minT(f) U maxF(f)` is an antichain (ABM functions), establishing their correspondence with Erdos-Graham splits of maximal antichains and analyzing how boundary flips convert arbitrary monotone functions into ABM functions.

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Universal Poset ABM Equivalence, Antichain-Split Disjointness & Dictator Threshold `n >= 2` (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)** over ARBITRARY posets `(P, <=)`: (a) exact iff characterization: `minT(f) U maxF(f)` is an antichain `<->` no `y in maxF(f), x in minT(f)` satisfies `y <= x`; (b) universal disjointness `(down A_0) cap (up A_1) = empty` for ANY antichain split `(A_0, A_1)` in ANY transitive poset; and (c) exact dictator threshold witness showing `x_0` fails ABM at `n = 1` (`0 < 1`) and is ABM for `n >= 2` (`{1, 2}` at `n=2`, `{1, 6}` at `n=3`).
2. **Exhaustive Dedekind & ABM Enumeration (`n = 1..4`) (Python `0/0/0`):** Enumerates all monotone Boolean functions through `n = 4` (`D(1..4) = [3, 6, 20, 168]`), computes exact ABM counts `[2, 4, 11, 72]`, and certifies that EVERY ABM function yields a maximal-antichain Erdos-Graham split.
