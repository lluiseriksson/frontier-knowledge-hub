# Sweep #9814 — Derived Representation Varieties of Perfect Stacks & Fourier-Mukai Traces (`arXiv:2609.09633`, Cycle #707)

- **Date:** 2026-12-05
- **Paper:** *Representation Varieties of Stacks and Trace Maps*, `arXiv:2609.09633` (`Derived Algebraic Geometry & Shifted Symplectic Character Stacks`)
- **Contribution:** [#9430 — `contributions/2026-12-05_stack_rep_varieties_trace/NOTE.md`](../contributions/2026-12-05_stack_rep_varieties_trace/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9844` | **Lemma ID:** `LEM-2026-12-05-333316066`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_stack_rep_varieties_trace.py`, `-W error`, 76 exact torsor-dim/commutator/Connes-trace checks, sha256 `36bebd14a87452792e59486c24b63c2afaf8da1b4fa240dee8caaa25ea60a17b`) + Lean 4.36.0 (`StackRepVarietiesTrace.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `36bebd14a87452792e59486c24b63c2afaf8da1b4fa240dee8caaa25ea60a17b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Stacky derived representation moduli (`Section sec:ext-to-stacks`): defines `Rep_n(C) := X_C x_{Vect} {k^n}`, matching `Quot^{n,fr}_{O_X^n}(X) ~= Rep_n^{coh}(X) ~= Rep_n(QCoh(X)) ~= Rep_n(A)` on finitely presented affines (`Theorem thm:intro-affine-reps-all-agree`).
- Fourier-Mukai domain wall & trace (`Proposition prop:R-is-a-domain-wall`, `Theorem thm:intro-trace-map`): universal torsion sheaf `R` induces an `S^1`-equivariant `HH_*` map recovering the `BKR` trace `HC_*(A) -> L(A)_n`.
- Shifted symplectic character stacks (`Theorem thm:symplectic-structure`): `Quot^{n,fr}_{O_X^n}(X) -> Coh^n_0(X)` is a `GL_n`-torsor, pulling back a `(2 - d)`-shifted symplectic form from `Perf_{prop}(X)` when `O_X ~= K_X` (generalizing Goldman at `d = 2`).
