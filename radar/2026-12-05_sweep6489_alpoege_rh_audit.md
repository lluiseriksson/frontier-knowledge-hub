# Sweep #6489 — Dependency Audit Of Alpoge's 175k-File Lean Riemann Hypothesis Archive (`arXiv:2611.37492`, Cycle #457)

- **Date:** 2026-12-05
- **Paper:** *Does a Trivially True Predicate Invalidate a Kernel-Checked Proof? An Independent Build and Dependency Audit of the Alpoege Lean Archive for the Riemann Hypothesis*, `arXiv:2611.37492` (`cs.LO / math.NT`)
- **Contribution:** [#6276 — `contributions/2026-12-05_alpoege_rh_audit/NOTE.md`](../contributions/2026-12-05_alpoege_rh_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6514` | **Lemma ID:** `LEM-2026-12-05-333315817`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `38d16393a8c895809c73f7f9e9ef3698ef6154e0deeca5ae4dfda498d42a5c18`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reconciled all 1,478,219 reached constants across identical DFS/BFS closures (2,956,438 lines), 91 opaque declarations (89 Mathlib + 2 core, 0 in archive), and 23 benign meta matches (0 kernel bypass keywords).
Verified exact Type/Value Inclusion-Exclusion identities (|T u V| = |T| + |V| - |T n V|) across all 13 Audit3 watched symbols (anyGeometry 14=10+12-8, geoCl 18=14+13-9, OAt 8=5+6-3, zero eliminators across 8 recursor/casesOn symbols).
Formalized Schiller's SII-C CertGeo & GeoClWrap certificate transport in constructive zero-axiom Lean 4.36.0 (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound).
