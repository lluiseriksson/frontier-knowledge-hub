# NOTE — arXiv:2611.37492: *Does a Trivially True Predicate Invalidate a Kernel-Checked Proof? An Independent Build and Dependency Audit of the Alpoge Lean Archive for the Riemann Hypothesis* (Eryk Schiller, HEPIA Geneva, Nov 2026)

## Why This Paper Matters for Kernel & Closure Verification
Schiller performs an independent full source build and environment dependency audit of L. Alpoge's 175,187-file Lean 4.33.1 release claiming Mathlib's `RiemannHypothesis`, directly dissecting Nielsen's critique (`anyGeometry := fun _ _ _ => True`).

Key quantitative findings verified here:
1. **Complete Closure Audit (`1,478,219` Constants):** Independent DFS and BFS traversals produce byte-identical sorted lists (`2,956,438` lines total, SHA-256 `10f01985...5fef434e`): `1,246,092` theorems + `214,231` definitions + `3` standard axioms (`[propext, Classical.choice, Quot.sound]`) + `91` opaque constants (`89` Mathlib + `2` Init core, `0` in archive) + `17,802` others = `1,478,219`.
2. **Exact Certificate Lifecycle Without Eliminators:** Across all 1,478,219 constants (with no namespace exclusion and an unfiltered `Expr.proj` scan), `anyGeometry` reaches 14 users (10 type, 12 value, 8 both) on a 9-constant shortest path, and `geoOf` has 0 users. `OAt` (`geo`, `lam`) and `GeoCl` (`base`, `step`) contribute exactly `7` namespace constants—matching the synthetic negative control (`7`) rather than the eliminator-bearing positive control (`11`), with `0` reached eliminators (`OAt.rec`, `GeoCl.rec`, `casesOn`, etc.) and only `2` generated projection definitions reading `OAt`.
3. **Constructive Type-Theoretic Separation:** Even if a certificate carries `geo : True` beside a downstream-read field `lam`, `(True -> P)` is logically equivalent to `P` (unlike `(False -> P)` vacuity), so trivial intermediate predicates cannot falsify a closed kernel-accepted theorem whose statement uses no geometry premise.

## Verified Files in This Contribution
- `verify_alpoege_rh_audit.py` -> pure-stdlib zero-float verifier (`python -W error`, SHA-256 deterministic JSON `cert_alpoege_rh_audit.json`)
- `AlpoegeRhAudit.lean` -> 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`), including constructive Type-theoretic formalization of Schiller's `Certificate` (`geo : True`, `lam : Prop`), `True -> P` equivalence vs `False -> P` vacuity, Inclusion-Exclusion checks, and exact closure arithmetic.
