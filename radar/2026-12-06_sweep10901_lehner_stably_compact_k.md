# Sweep #10901 — Continuous K-Theory of Sheaves on Stably Locally Compact Spaces via Patch Compactly Supported Cohomology (`arXiv:2602.18245`, Cycle #904)

- **Date:** 2026-12-06
- **Paper:** *Algebraic K-theory of stably compact spaces*, `arXiv:2602.18245` (`Localizing Invariants of Large Categories, Stably Compact Spaces & Algebraic K-Theory`)
- **Contribution:** [#10352 — `contributions/2026-12-06_lehner_stably_compact_k/NOTE.md`](../contributions/2026-12-06_lehner_stably_compact_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10931` | **Lemma ID:** `LEM-2026-12-06-333316263`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lehner_stably_compact_k.py`, `-W error`, 1135 exact finite poset way-below, de Groot duality, and Sierpinski patch checks, sha256 `1edc06675fd2ac856e00961bc62ab40cd187037b7d81440809b16c1e1d8fbcd8`) + Lean 4.36.0 (`LehnerStablyCompactK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1edc06675fd2ac856e00961bc62ab40cd187037b7d81440809b16c1e1d8fbcd8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal stably compact localizing invariant formula (Theorems maintheorem, maintheoremmain2): evaluates F^{cont}(Sh(X,C)) as compactly supported cohomology on X^{patch} for dualizable C.
- Sheaf-cosheaf equivalence & additivity unification (Corollary sheavesequalcosheaves): proves F^{cont}(Sh(X,C)) ~= F^{cont}(Cosh(X,C)) via de Groot duality, recovering Waldhausen additivity and Efimov vanishing on Sh(R,C)_{>=0}.
