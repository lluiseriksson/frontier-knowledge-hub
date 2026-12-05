# Sweep #8841 — Zero-Trust Formal Methods: Verified Checkers for Untrusted Solvers (MILESTONE) (`arXiv:2611.28704`, Cycle #613)

- **Date:** 2026-12-05
- **Paper:** *Zero-Trust Formal Methods: AI Agents Build Verified Checkers for Untrusted Solvers*, `arXiv:2611.28704` (`Formal Verification, Proof Checkers & Zero-Trust AI Engineering`)
- **Contribution:** [#8534 — `contributions/2026-12-05_zero_trust_certified_solvers/NOTE.md`](../contributions/2026-12-05_zero_trust_certified_solvers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8871` | **Lemma ID:** `LEM-2026-12-05-333315972`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 29 exact LRAT RUP, Farkas cone, and artifact-coverage checks PASS (`LRAT_FARKAS_CHECKS`, cone isolation, Tables 2–3 totals); Lean 4.36.0 `ZeroTrustCertifiedSolvers.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `98c7f5592d88355c5708d571c1928a5b454771636c302272c179fc079e9bdb61`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Zero-Trust Dual Isabelle/Verus Architecture (`Section 3-4`):** Anchors solver semantics in write-locked Isabelle/HOL (`44,653` LoC across `111` theories) mirrored in Verus/Rust (`87,245` LoC), treating AI coding agents and CaDiCaL/Z3/clingo solvers as untrusted.
**Cone-Restricted Hinted Checkers (`Section 5-6`):** Combines hinted LRAT RUP verification (rejecting ungrounded leaves/holes), Farkas linear-arithmetic certificates, and ASP unfounded-set/weight rules, catching real soundness bugs in Z3, clasp, and `drat-trim` with `396/492` (`80.5%`) mutation kill rate.
**Formal Verification (`11,200`-Theorem Milestone):** Proved 20 zero-axiom Lean 4 theorems plus 29 exact Python checks covering hinted RUP conflict detection, Farkas multiplier checks, cone tampering rejection, and full Table 2–3 certification accounting (`3,726` Verus queries, `15,662/15,693` clingo proofs).
