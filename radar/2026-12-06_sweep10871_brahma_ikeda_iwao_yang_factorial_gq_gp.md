# Sweep #10871 — Neutral-Fermion VEV Realizations, Pfaffian Formulas & Transition Coincidence for Factorial gp/gq (`arXiv:2603.20865`, Cycle #874)

- **Date:** 2026-12-06
- **Paper:** *Neutral-Fermion constructions of factorial gp-and gq-Functions*, `arXiv:2603.20865` (`Equivariant Grassmannian K-Theory, Neutral Fermions & Factorial Symmetric Functions`)
- **Contribution:** [#10322 — `contributions/2026-12-06_brahma_ikeda_iwao_yang_factorial_gq_gp/NOTE.md`](../contributions/2026-12-06_brahma_ikeda_iwao_yang_factorial_gq_gp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10901` | **Lemma ID:** `LEM-2026-12-06-333316233`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_brahma_ikeda_iwao_yang_factorial_gq_gp.py`, `-W error`, 34 exact hyperoctahedral Weyl/Pfaffian^2=det and equivariant transition checks, sha256 `3c005ed253ff2d0eac5403a9234ad3c53ccd0ee77bca6b589f0e1abe69ce4c7f`) + Lean 4.36.0 (`BrahmaIkedaIwaoYangFactorialGqGp.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3c005ed253ff2d0eac5403a9234ad3c53ccd0ee77bca6b589f0e1abe69ce4c7f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Fermionic VEV & Pfaffian formula (Theorems thm:GP as VEV, thm: gq VEV, Corollary cor:Pf gq): realizes GP, GQ, and dual gq as vacuum expectation values and expresses gq as a single Pfaffian.
- Transition Jacobi-Trudi & Grothendieck formulas (Theorems thm:gq(xb), thm:gp expansion): computes equivariant parameter-shift matrices in terms of type-A factorial Grothendieck polynomials.
- Quadruple coincidence symmetry (Eq. eq:coincidence): proves C^{gq}_{lam,mu}(b,c) = C^{gp}_{lam,mu}(b,c) = C^{GP}_{mu,lam}(c,b) = C^{GQ}_{mu,lam}(c,b).
