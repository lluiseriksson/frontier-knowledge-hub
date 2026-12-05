# Zero-Trust Formal Methods: Verified Checkers for Untrusted Solvers (`arXiv:2611.28704`)

- **Paper:** Tobias Philipp, *Zero-Trust Formal Methods: AI Agents Build Verified Checkers for Untrusted Solvers* (`arXiv:2611.28704`).
- **Source inspected:** `main.tex` (`1-380`)
- **Core Architectural & Mathematical Takeaways:**
  1. **Zero-Trust Dual-Checker Verification Architecture (`Section 3–4`):**
     - Neither the AI coding agents nor downstream SAT (`CaDiCaL`), SMT (`z3`), and ASP (`clingo`/`clasp`) solvers—nor the verifier's own AIR$\to$SMT translation—are trusted implicitly.
     - Specifications are reviewed, frozen under environment-enforced write locks, anchored in Isabelle/HOL (`44,653` LoC across `111` theories) with exported reference checkers, and mirrored line-by-line in Verus/Rust (`87,245` LoC across SMT/ASP/LRAT checkers) backed by strict trust manifests.
  2. **Cone-Restricted Proof Certificates & Hint-Driven Checkers (`Section 5–6`):**
     - Only certificate steps in the backward dependency cone from the empty clause (or final `optimum`) must pass; any hole stops acceptance immediately, and live-assertion checks bind assumptions directly to the parsed input (`push`/`pop` scoping).
     - Combines LRAT hinted RUP checks (sound modulo `¬sat(f)`, rejecting RAT steps inside SMT), Farkas linear-arithmetic certificates ($\sum_i \lambda_i A_i = 0,\ \lambda_i \ge 0,\ \sum \lambda_i b_i < 0$), ASP unfounded-set loop formulas (`u`), weight-rule cutting planes (`w`), and lexicographic optimality bounds (`o`).
  3. **Empirical Coverage, Loop Closure & Defect Discovery (`Section 7`):**
     - Certifies and translation-validates `3,726 / 3,726` Verus queries across `20` crates (`3,710` dual-checked SMT + `16` bit-blasted BV), `206 / 206` LRAT proofs up to `4.6 GB` (`0.38x` time vs `lrat-trim` on 8 threads, `12x` faster than `drat-trim` `lrat-check`, `8x` faster than `cake_lpr`), and `15,662 / 15,693` `clingo` proofs (`3,521 / 3,530` in default config).
     - Independent red-teaming & mutation testing killed `396 / 492` (`80.5%`) executable mutants and caught spurious verifier bugs (quoted/unquoted alias, lambda-binder capture, swapped exit verdict) that agent self-tests missed, plus soundness bugs in `z3`, `clasp`, and `drat-trim`.
- **Artifacts:**
  - Exact rational verifier: `verify_zero_trust_certified_solvers.py`
  - Zero-axiom Lean 4 formalization: `ZeroTrustCertifiedSolvers.lean`
