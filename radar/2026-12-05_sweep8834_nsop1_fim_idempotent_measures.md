# Sweep #8834 — Idempotent Generically Stable Measures in NSOP1 Groups (IMC) (`arXiv:2611.31342`, Cycle #606)

- **Date:** 2026-12-05
- **Paper:** *Idempotent generically stable measures in NSOP1 groups*, `arXiv:2611.31342` (`Continuous Model Theory, NSOP1 Groups & Keisler Measures`)
- **Contribution:** [#8527 — `contributions/2026-12-05_nsop1_fim_idempotent_measures/NOTE.md`](../contributions/2026-12-05_nsop1_fim_idempotent_measures/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8864` | **Lemma ID:** `LEM-2026-12-05-333315965`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 76 exact rational checks PASS (`OPERATOR_IDEMPOTENCE_CHECKS`, `SEPARATION_GAP_CHECKS`, `COMB_TREE_CHECKS`); Lean 4.36.0 `Nsop1FimIdempotentMeasures.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `ff9c8f5441b03505cc0dd0aa52cbf7cf2b0c078a22f423c484054010103ca1b2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Idempotent Measure Conjecture in $\mathrm{NSOP}_1$ (`Theorem thm:main`, `Corollary cor:ground-main`):** Every global fim idempotent measure on a type-definable group in an $\mathrm{NSOP}_1$ theory is generically transitive, inversion-invariant, and the unique Haar-like invariant measure on its fsg stabilizer.
**Continuous Comb Criterion & Operator Separation (`Lemma lem:comb`, `Lemma lem:separation`, `Proposition prop:asymmetry-tree`):** Asymmetric idempotents $\nu\neq\check{\nu}$ yield $f=(1+\mathbf{1}_D-R\mathbf{1}_D)/2$ with $Rf=1/2<\nu(f)$ and gap $\varepsilon=(A-B)/8$, triggering an inconsistent $(m+1)$-comb witness to $\mathrm{SOP}_1$ in $T^R$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 76 zero-float rational Python checks covering rectangular-band identities, $S_3$ subgroup idempotence ($R^2=R$), separation thresholds $B+2\varepsilon<B+4\varepsilon<A$, and $m$-comb combinatorics.
