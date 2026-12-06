# Sweep #11401 — Refutation of the DG Version of Han's Conjecture via Weyl Algebra Compactification (`arXiv:2512.12460`, Cycle #959)

- **Date:** 2026-12-06
- **Paper:** *A counterexample to DG version of Han's conjecture*, `arXiv:2512.12460` (`Noncommutative Algebraic Geometry & DG Algebras`)
- **Contribution:** [#10739 — `contributions/2026-12-06_liu_shen_counterexample_dg_han_conjecture/NOTE.md`](../contributions/2026-12-06_liu_shen_counterexample_dg_han_conjecture/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11431` | **Lemma ID:** `LEM-2026-12-06-333316318`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_liu_shen_counterexample_dg_han_conjecture.py`, `-W error`, 882 exact char-0 Weyl commutator, char-p centrality & Lemma M+- quasi-isomorphism checks, sha256 `025704964e94f6d058340b308ae0a6229beafe8aaf73851040f58ac0e76e76d3`) + Lean 4.36.0 (`LiuShenCounterexampleDgHanConjecture.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `025704964e94f6d058340b308ae0a6229beafe8aaf73851040f58ac0e76e76d3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- DG Han Counterexample (Theorem 1.3): refutes the finite-dimensional DG generalization of Han's conjecture via a smooth categorical compactification of A_1.
- Internal-External DG Submodule Quasi-Isomorphism (Lemma 2.6): proves N_- -> N_+ is always a quasi-isomorphism for graded submodules N <= M.
