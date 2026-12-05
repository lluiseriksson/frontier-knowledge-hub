# Sweep #9779 — Frobenius Exact Structures and Weak Serre Functors in Enriched Functor Categories (`arXiv:2610.40746`, Cycle #672)

- **Date:** 2026-12-05
- **Paper:** *Homotopy in Enriched Functor Categories: Frobenius Exact Structures and Weak Serre Functors*, `arXiv:2610.40746` (`Homological Algebra & Enriched Category Theory / Triangulated Categories`)
- **Contribution:** [#9395 — `contributions/2026-12-05_enriched_frobenius_weak_serre/NOTE.md`](../contributions/2026-12-05_enriched_frobenius_weak_serre/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9809` | **Lemma ID:** `LEM-2026-12-05-333316031`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_enriched_frobenius_weak_serre.py`, `-W error`, 190 exact N-complex/periodic/Serre checks, sha256 `13da602f01e6aa24b1cbe4215f941280ee44bc836424b3c8e2b0c9ea3626bc98`) + Lean 4.36.0 (`EnrichedFrobeniusWeakSerre.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `13da602f01e6aa24b1cbe4215f941280ee44bc836424b3c8e2b0c9ea3626bc98`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enriched objectwise-split exact structure (`Theorem theo:proj-inj`, `Cor. thm:frob`): encoding local endomorphism monoids `R_A = A(A, A)` via adjoint triples `(q, ev, p)` yields explicit sufficient conditions for `E_{lowt}-Proj = E_{lowt}-Inj`, producing algebraic triangulated categories `St([A, V]_0)` even over non-abelian quasi-abelian categories like Banach spaces `Ban`.
Left/right-weak Serre `V`-functors (`Theorem thm:homotopy`): characterizes abstract morphisms factoring through projectives/injectives purely by objectwise `R_{F(A)}`-morphism families.
Unified chain & periodic homotopy: recovers Gillespie's `N`-chain complex homotopy category `K_N(R)` (`d^N = 0`) and Peng-Xiao's `m`-periodic cycle complex relative homotopy category `K_{equiv_m}(C)` as instances of `[L_V, B]_0`.
Free `V`-enrichment & Morita context rings (`Prop. free-V-cat`): translates ordinary quiver/diagram functors `Fun(L, B_0)` faithfully into `[L_V, B]_0` preserving exactness and dualizability.
