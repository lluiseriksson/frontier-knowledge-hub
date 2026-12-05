# Frobenius Exact Structures & Weak Serre Functors in Enriched Categories (arXiv:2610.40746)

- **Author:** Sinem Odabaşı (Universidad de Murcia)
- **Core Results:**
  - **Enriched Functor Frobenius Criterion (`Theorem theo:proj-inj` & `Corollary thm:frob`):** Over any weakly idempotent complete additive closed symmetric monoidal category `V` (covering `R-Mod`, `Qcoh(X)`, and quasi-abelian Banach spaces `Ban`), equips `[A, V]_0` with the objectwise split exact structure `E_{lowt}` via local monoids `R_A = A(A, A)` and adjoint triples `(q, ev, p)`, giving Conditions 1 & 2 under which `E_{lowt}-Proj = E_{lowt}-Inj` and `St([A, V]_0)` is triangulated.
  - **Weak Serre Functors & Intrinsic Homotopy (`Theorem thm:homotopy`):** Defines left/right-weak Serre `V`-functors on `A` to characterize abstract Frobenius null-homotopy intrinsically as objectwise families of `R_{F(A)}`-morphisms, simultaneously unifying `N`-complex chain homotopy (`d^N = 0`) and `m`-periodic cycle complex relative homotopy (`K_{≡_m}(C)`).
- **Verification:** `verify_enriched_frobenius_weak_serre.py` + `EnrichedFrobeniusWeakSerre.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
