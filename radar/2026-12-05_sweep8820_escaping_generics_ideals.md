# Sweep #8820 — Escaping Functions & Weak 1-Generics Over Turing Ideals (`arXiv:2611.06439`, Cycle #592)

- **Date:** 2026-12-05
- **Paper:** *Escaping and generics over ideals*, `arXiv:2611.06439` (`Computability Theory, Weihrauch Reductions & Turing Ideals`)
- **Contribution:** [#8513 — `contributions/2026-12-05_escaping_generics_ideals/NOTE.md`](../contributions/2026-12-05_escaping_generics_ideals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8850` | **Lemma ID:** `LEM-2026-12-05-333315951`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 194 exact checks PASS (`FACTORIAL_BRANCHING_CHECKS=9`, `MODULUS_INVARIANT_CHECKS=171`, `BAIRE_CANTOR_CHECKS=8`, `DNC_AVOIDANCE_CHECKS=6`); Lean 4.36.0 `EscapingGenericsIdeals.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `2c94633911f08c1c7c094817548a769359ac6a492a4d31bc77ff50197431c732`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Ideal Separation Theorem (`Theorem thm:dnc-separation`, `thm:2dnc-strong-separation`):** Every countable Turing ideal $\mathcal{I} \models \mathsf{DNC}$ admits an $\mathcal{I}$-escaping function that $\mathcal{I}$-computes no weakly $\mathcal{I}$-generic sequence (with strong separation under $2$-$\mathsf{DNC}$).
**Finite-Splitting Modulus Trees (`Lemma lem:dnc-separation-branching`):** Id-bounded $Z'$-modulus approximations change $\le n$ times at level $n$, bounding normalized children per node by $n+1$ and level-$n$ width by $(n+1)!$ so $\mathsf{DNC}$ avoids $B_n$.
**Exact Finite Coding & Dichotomy Checks:** Formalized 20 zero-axiom Lean 4 theorems plus 194 Python checks covering factorial branching bounds, modulus change invariants, pigeonhole $\mathsf{DNC}$ avoidance, and Baire-to-Cantor encoding.
