# Sweep #17194 — Maximal Compact Aut Subgroups (`arXiv:2612.07181`, Cycle #1412)

- **Date:** 2026-12-07
- **Paper:** *Some maximal compact subgroups of Aut(X,mu) and Aut(X,[mu])*, `arXiv:2612.07181` (`math.GR`)
- **Contribution:** [#16082 — `contributions/2026-12-07_maximal_compact_automorphisms/NOTE.md`](../contributions/2026-12-07_maximal_compact_automorphisms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17224` | **Lemma ID:** `LEM-2026-12-07-333316771`
- **Verification:** **CLEAN PASS** — verify_maximal_compact_automorphisms.py verified ultrametric truncation d_tilde = min(eps, d) enlarging |Isom| from 4 to 24, [O_n:SO_n]=2, and Sym(3) obstruction (SHA-256 `ee7636195d715dc40fb5094ab9ed21c18dd9e815a5f0c3d4c4906c828069a757`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized discrete ultrametrics and proved `truncUltra_triangle`: `min(eps, d(x, y))` preserves the strong triangle inequality (`prop.HomeoCantor`).
- Proved `isom_preserved_under_trunc` showing every `d`-isometry stays an isometry of `min(eps, d)` alongside determinant parity `[O_n : SO_n] = 2`.
- Verified explicit Cantor-tree isometry jump `4 -> 24` under `eps = 1` truncation and `Sym(3)` 3-cycle obstruction to 2-torsion maximality.
