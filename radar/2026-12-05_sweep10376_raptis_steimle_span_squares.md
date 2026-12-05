# Sweep #10376 — The Span-Squares Adjunction, Localization Models & Q = S = Squares K-Theory (`arXiv:2606.10052`, Cycle #824)

- **Date:** 2026-12-05
- **Paper:** *The span-squares adjunction*, `arXiv:2606.10052` (`Double Infinity-Categories, Span Formalisms & K-Theory Model Equivalences`)
- **Contribution:** [#9914 — `contributions/2026-12-05_raptis_steimle_span_squares/NOTE.md`](../contributions/2026-12-05_raptis_steimle_span_squares/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10406` | **Lemma ID:** `LEM-2026-12-05-333316183`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_raptis_steimle_span_squares.py`, `-W error`, 42 exact double-category-square/staircase-duality/localization checks, sha256 `53e97c2d3b7ad51dd9e433b792eaf558a3fb90ac71374817684e79362c7dca59`) + Lean 4.36.0 (`RaptisSteimleSpanSquares.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `53e97c2d3b7ad51dd9e433b792eaf558a3fb90ac71374817684e79362c7dca59`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal property of Span (Theorem span-constr): proves Span -| Sq(-)^{op_2}, giving exact coherent double-functor data for Span(D) -> C (vital for 6FF and Mackey functors).
- Localization via relative spans (Theorem thm:loc_as_span): identifies Span Sq(C, W) with C[W^{-1}] and recovers Rezk's relative nerve.
- K-theory model unification (Theorem S-constr): proves Q(X^{op_2}) ~= S(X) and |Q(D)| ~= |S(D)| ~= |D|, unifying Q, Waldhausen S, cobordism, and squares K-theory.
