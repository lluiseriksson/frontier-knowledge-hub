# Sweep #16712 — NP-Hardness of 4-L(2,1)-Labeling on Unit Disk Graphs (`arXiv:2612.07528`, Cycle #1375)

- **Date:** 2026-12-07
- **Paper:** *NP-hardness of the L(2, 1)-labeling problem on unit disk graphs*, `arXiv:2612.07528` (`cs.DS/cs.CG/cs.DM`)
- **Contribution:** [#15635 — `contributions/2026-12-07_l21_unit_disk_np_hardness/NOTE.md`](../contributions/2026-12-07_l21_unit_disk_np_hardness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16742` | **Lemma ID:** `LEM-2026-12-07-333316734`
- **Verification:** **CLEAN PASS** — 31/31 exhaustive 4-L(2,1) P4 table, equality-wire, 1-in-3 clause & UDG K_{1,3} checks pass (SHA-256 `69aa0b435f96609ae48f845312b18954f01d5d85de2169f430f90d22c4131a6e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively checked Lemma lem:P4 (Table tab:P4) exact solution pairs across {0,1,2,3,4}^2 and Lemma lem:equality-wire forced parity alternation p_i=2, m_i=4-t.
- Exhaustively checked 10-vertex clause-core gadget lem:clause-core admits 4-L(2,1)-extensions iff |{i : phi(l_i) != phi(c)}| == 1 (exact 1-in-3 SAT clause).
- Verified integer unit-disk K_{1,3} geometric realization strictly forces center into {0, 4} while K_{1,4} admits zero 4-L(2,1)-labelings, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
