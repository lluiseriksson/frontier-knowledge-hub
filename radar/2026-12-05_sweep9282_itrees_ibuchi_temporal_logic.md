# Sweep #9282 — Compositional iBuchi LTL Specifications & Guarded Future VCs for ITrees (`arXiv:2611.27553`, Cycle #629)

- **Date:** 2026-12-05
- **Paper:** *Compositional Temporal Specifications for Interaction Trees (arXiv:2611.27553)*, `arXiv:2611.27553` (`Formal Verification / Temporal Logic & Coinduction`)
- **Contribution:** [#8948 — `contributions/2026-12-05_itrees_ibuchi_temporal_logic/NOTE.md`](../contributions/2026-12-05_itrees_ibuchi_temporal_logic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9312` | **Lemma ID:** `LEM-2026-12-05-333315988`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_itrees_ibuchi_temporal_logic.py) passed 371 exact Char-algebra, LTL TrSat-Bind, 8-preorder DAG, and guarded prefix-VC checks (`CERT_SHA256=9c0c798e4ac7462956c03bf75fb2cc5bc561c58c7d10c89ea66da772b7477482`); Lean 4.36.0 (`ItreesIbuchiTemporalLogic.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `9c0c798e4ac7462956c03bf75fb2cc5bc561c58c7d10c89ea66da772b7477482`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked CharSat Boolean/De Morgan laws, U -> W <- G implications, and TrSat-Bind prefix splitting across all 81 length-4 traces over {req, ack, idle} (371 checks).
Verified transitive closure of the 8-preorder simulation/bisimulation/trace-inclusion lattice and guarded Fixpoint gen_spec prefix checks on lock/req liveness patterns.
Lean 4 ItreesIbuchiTemporalLogic.lean verified 20 theorems cleanly (zero bad axioms, CERT_SHA256 9c0c798e4ac7462956c03bf75fb2cc5bc561c58c7d10c89ea66da772b7477482).
