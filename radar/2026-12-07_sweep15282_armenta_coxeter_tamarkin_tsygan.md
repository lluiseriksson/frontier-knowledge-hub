# Sweep #15282 — Coxeter Automorphism on Tamarkin-Tsygan Calculus (`arXiv:2606.15595`, Cycle #1280)

- **Date:** 2026-12-07
- **Paper:** *The Coxeter transformation as an automorphism of the Tamarkin-Tsygan calculus*, `arXiv:2606.15595` (`math.RT`)
- **Contribution:** [#14284 — `contributions/2026-12-07_armenta_coxeter_tamarkin_tsygan/NOTE.md`](../contributions/2026-12-07_armenta_coxeter_tamarkin_tsygan/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15312` | **Lemma ID:** `LEM-2026-12-07-333316639`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`53/53` exact-Q checks, SHA-256 `19af6808...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `19af6808`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Lemma lem:coxmatrix, D_4 vs A_4 Coxeter polynomials x^4+x^3+x+1 vs x^4+x^3+x^2+x+1, and P C P^T congruence / C^T transpose invariance over Q.
Independently confirmed Example ex:notcomplete cospectral 8-vertex trees share Coxeter polynomial (x+1)^4(x^4-3x^3+x^2-3x+1) with rank(Phi+I)=4 and Beilinson B_1..B_4 satisfy (x+(-1)^n)^{n+1}.
Formalized 20 zero-axiom Lean 4.36.0 theorems for D4/A4/B2 Coxeter equations, Cayley-Hamilton annihilation, trace-square gap, and Happel obstruction.
