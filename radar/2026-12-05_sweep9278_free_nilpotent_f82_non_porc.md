# Sweep #9278 — Non-PORC Ideal Counting & Counterexample to Uniformity in Free Nilpotent F_{8,2} (`arXiv:2611.37339`, Cycle #625)

- **Date:** 2026-12-05
- **Paper:** *Non-PORC ideal counting in two-generator free nilpotent Lie rings*, `arXiv:2611.37339` (`Asymptotic Group Theory, Subgroup Zeta Functions & Nilpotent Lie Rings`)
- **Contribution:** [#8944 — `contributions/2026-12-05_free_nilpotent_f82_non_porc/NOTE.md`](../contributions/2026-12-05_free_nilpotent_f82_non_porc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9308` | **Lemma ID:** `LEM-2026-12-05-333315984`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 113 exact discriminant, Chebotarev F_p root-count, Witt-dimension & graded/ungraded lift checks PASS (`CUBIC_DISC_S3=46944`, `NP_CHEBOTAREV_RESIDUE_SPLITS`, `F82_P8_PORD_LIFT_CHECKS`); Lean 4.36.0 `FreeNilpotentF82NonPorc.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `551df1642061b03b5e3637003fe57bd40c34c0f6421e036826d7d179c5fd4b82`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Refutation of Grunewald–Segal–Smith RFORC (`thm:non_uniform`, `thm:p13_nonporc`):** Establishes $a_{p^{13}}^{\triangleleft}(F_{8,2}) = P_{\mathrm{ord}}(p) + p^{17}(p^2-1)(2p-1)N_p$ at index $p^{13}$, breaking uniformity already at nilpotency class $8$ despite polynomiality throughout classes $1 \le c \le 7$.
**Graded Determinant & Lazard $p$-Group Bridge (`thm:class_8`, `thm:graded-orbits`):** Layer profile $(2,1,2,2,2,2,1,1)$ yields graded ideal count $P_8(q) + (q^3-q)N_q$ and $p^3 + 6p^2 + 52p + 175 + 2N_p$ Lazard $p$-groups of order $p^{13}$ ($p > 8$).
**$S_3$ Galois Non-PORC Proof (`sec:arithmetic`, `prop:nonporc`):** Irreducibility mod $5$ and non-square discriminant $46944 = 2^5 \cdot 3^2 \cdot 163$ give $\mathrm{Gal}(K/\mathbb{Q})\cong S_3$, splitting $N_p\in\{0,3\}$ inside every residue $1\pmod m$; verified by `113` checks (`CERT_SHA256=551df1642061b03b5e3637003fe57bd40c34c0f6421e036826d7d179c5fd4b82`) + `20` zero-axiom Lean 4 theorems.
