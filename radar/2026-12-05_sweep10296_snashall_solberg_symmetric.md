# Sweep #10296 — Trivial Extension of Xu-Snashall Algebra Refutes Snashall-Solberg for Symmetric Algebras (`arXiv:2608.17706`, Cycle #744)

- **Date:** 2026-12-05
- **Paper:** *A Symmetric Counterexample to the Snashall-Solberg Conjecture*, `arXiv:2608.17706` (`Hochschild Cohomology & Selfinjective Algebras`)
- **Contribution:** [#9834 — `contributions/2026-12-05_snashall_solberg_symmetric/NOTE.md`](../contributions/2026-12-05_snashall_solberg_symmetric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10326` | **Lemma ID:** `LEM-2026-12-05-333316103`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_snashall_solberg_symmetric.py`, `-W error`, 3377 exact 7-dim-Xu-Snashall/14-dim-T(A)/unimodular-Frobenius checks, sha256 `f855eeb6fa0e5db3fabfa7321ca994f0478dcae138dfc31649968495cfb33f49`) + Lean 4.36.0 (`SnashallSolbergSymmetric.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f855eeb6fa0e5db3fabfa7321ca994f0478dcae138dfc31649968495cfb33f49`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- First selfinjective counterexample (`Theorem Theorem: selfinjective counterexample`): establishes HH^*(T(A))/N is not finitely generated in any characteristic.
- Graded Hochschild surjection (`Theorem Theorem: surjection of Hochschild cohomology`): uses p: T(A) -> A and iota: A -> T(A) (p o iota = id_A) to push non-finite generation down from HH^*(A)/N.
- Indecomposability mechanism (`Theorem thm:xu-snashall`): K + K[x,y]y (char 2) and K + K[x^2, y^2]y^2 (char != 2) generate infinitely many elements of minimal y-degree outside (R_+)^2.
