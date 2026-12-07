# Sweep #17205 — Type C Lie Poset Index (`arXiv:2612.06536`, Cycle #1423)

- **Date:** 2026-12-07
- **Paper:** *A combinatorial index formula for type C Lie poset algebras of arbitrary height*, `arXiv:2612.06536` (`math.CO`)
- **Contribution:** [#16093 — `contributions/2026-12-07_typec_lie_poset_index/NOTE.md`](../contributions/2026-12-07_typec_lie_poset_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17235` | **Lemma ID:** `LEM-2026-12-07-333316782`
- **Verification:** **CLEAN PASS** — verify_typec_lie_poset_index.py computed exact Q-rank = 8 on the 9x9 Kirillov form for height-3 contact algebra (index = 1), matching formula 2 - 3 + 2*1 = 1 (SHA-256 `54d8e308ae1cbf79cf603afdfdbc82edc35720d52358cd3f1c5a2143603af6bb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized `typeCUpperIdx`, `typeCFullIdx`, Frobenius Borel chain `frobenius_borel_full = 0`, and odd-parity divisibility `odd_parity_sum_div2` in zero-axiom Lean 4.36.0.
- Built the exact 9-dimensional symplectic matrix algebra in `sp_6` (`ex:heightthree-contact`) and verified `rank(Kirillov(F)) = 8`, confirming index `1` (contact).
- Verified Mayers-Russoniello Type C index identities across height-1, height-3, and changed-entry `sp_8` families.
