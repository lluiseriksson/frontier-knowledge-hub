# Sweep #437 — Which Groups Are Automorphism Groups of Racks?: 3/4 ZERO-AXIOM Lean 4 Formalization of lem:key & Q_8 Obstruction (thm:criterion) + Generalized Quaternion / Dic_3 Scope Audit (`arXiv:2612.01235`)

- **Date (UTC):** 2026-12-02T21:09:27Z
- **Original author(s):** G. Militaru ([arXiv:2612.01235](https://arxiv.org/abs/2612.01235))
- **Contribution:** `contributions/2026-12-02_rack-automorphism-groups-key-lemma-q8-obstruction-and-dic3-contrast-lean` (#420)
- **Verification:** Python `0/0/0` (`27fde60fc8e9645d`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `3` axiom-free)
- **Key verified results:**
  - **`3/4` ZERO-AXIOM Lean 4 Formalization (`4/4`, `0 Classical.choice`, `3` axiom-free):** proves BOTH parts of Lemma `lem:key` (`r_x in C_G(G_x)` and orbit centralizer morphism `psi`) with ZERO axioms (`[]`), proves the `Q_8` non-rack-automorphism obstruction (`thm:criterion`) with ZERO axioms, and certifies the dihedral quandle `R_3` (`Aut(R_3) = S_3`).
  - **First-Principles Generalized Quaternion & Dicyclic Scope Audit:** verifies `thm:criterion` across `Q_8, Q_16, Q_32` (2-groups where `K = {1}` is forced), explicitly contrasts `Dic_3` (odd `n = 3`, where `C_3` yields `C(a) = C_3 * Z` outside the 2-group obstruction), and verifies `Aut(R_n)` for `n = 3, 4, 5` (`0/0/0`).
