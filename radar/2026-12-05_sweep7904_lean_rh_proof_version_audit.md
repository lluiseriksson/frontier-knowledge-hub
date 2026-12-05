# Sweep #7904 — Lean RH Proof Version Audit (`arXiv:2611.38669`, Cycle #562)

- **Date:** 2026-12-05
- **Paper:** *Pruned or Rewritten? Tracing Declarations Across Three Versions of a 17-Million-Line Lean Proof of the Riemann Hypothesis, Based on Eduinformatics*, `arXiv:2611.38669` (`Formal Verification / Lean 4 Artifact Analysis / Dependency Graphs`)
- **Contribution:** [#7636 — `contributions/2026-12-05_lean_rh_proof_version_audit/NOTE.md`](../contributions/2026-12-05_lean_rh_proof_version_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7934` | **Lemma ID:** `LEM-2026-12-05-333315922`
- **Verification:** **CLEAN PASS** — verify_lean_rh_proof_version_audit.py + LeanRhProofVersionAudit.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `81d95669b389afa9aacc2e9f8550647f7a9357020ddb0a89b534eecbcfdad859`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reconciled all integer partitions and percentages in Tabs. 1-6: only 47 of 26,018 declarations (0.181%) in version (3) share strict counterparts with (2), while 826,654 of 871,784 (94.8%, 10,432,860 lines) in (2) are reachable from Main.
Confirmed pruning lower bound separates rewriting (10,154,662 declaration lines reduction, 97.33% of reachable (2)) from reachability deletion (at most 304,201 lines, 2.83%).
Verified executable auxiliary-root folding, strict priority matching A > B > C40 > C > E > N, true-zero partition (326 = 114 + 146 + 66), and acyclic Lib -> New = 0 layering.
