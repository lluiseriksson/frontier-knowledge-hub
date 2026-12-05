# Sweep #9833 — Singular Equivalences of n-Adjoint Type & Homological Conjecture Reductions (`arXiv:2609.03365`, Cycle #726)

- **Date:** 2026-12-05
- **Paper:** *Singular equivalences of n-adjoint type and standard eventually homological isomorphisms*, `arXiv:2609.03365` (`Representation Theory of Algebras & Singularity Categories`)
- **Contribution:** [#9449 — `contributions/2026-12-05_singular_equiv_n_adjoint/NOTE.md`](../contributions/2026-12-05_singular_equiv_n_adjoint/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9863` | **Lemma ID:** `LEM-2026-12-05-333316085`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_singular_equiv_n_adjoint.py`, `-W error`, 26 exact Nakayama-syzygy/adjoint-ladder/Cartan-det checks, sha256 `dfbcce1a8b234c882e2658a7b7be98980be19a86260b63145267ef7d37738b6c`) + Lean 4.36.0 (`SingularEquivNAdjoint.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `dfbcce1a8b234c882e2658a7b7be98980be19a86260b63145267ef7d37738b6c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Standard eventually homological isomorphisms (`Theorems Thm-EvHomIso-..., Thm-EssSurjEHI=SingEqWithLeftAdj`): characterizes derived-level EHI via `otimes`-(co)perfect bimodule complexes and shows essentially surjective ones yield standard singular equivalences with canonical left adjoint.
- `n`-Adjoint singular equivalences (`Theorem Thm-Exist-SingEquAdjTye-FD`): provides opposite-algebra, tensor-product, algebra-homomorphism, and idempotent constructions generalizing level-wise Morita singular equivalences (`Example Ex-SE2AT-NotSEMTWL`).
- Homological conjecture reductions (`Theorems Thm-SE2AT-FDC, HH-Han, SE3AT-GSC-ARC, HCH-Happel-Fg`): preserves `FDC` and Han's property for `n >= 2`, and `GSC`, `ARC`, Gorensteinness, Happel's property, and `Fg` for `n >= 3`.
