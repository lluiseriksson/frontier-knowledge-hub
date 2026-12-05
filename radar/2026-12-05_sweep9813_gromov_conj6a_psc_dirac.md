# Sweep #9813 — Proof of Gromov's Conjecture 6a on Complete Metrics of Uniformly PSC (`arXiv:2609.10442`, Cycle #706)

- **Date:** 2026-12-05
- **Paper:** *Nonexistence of complete metrics with uniformly positive scalar curvature*, `arXiv:2609.10442` (`Differential Geometry & Index Theory (Scalar Curvature / Dirac Operators)`)
- **Contribution:** [#9429 — `contributions/2026-12-05_gromov_conj6a_psc_dirac/NOTE.md`](../contributions/2026-12-05_gromov_conj6a_psc_dirac/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9843` | **Lemma ID:** `LEM-2026-12-05-333316065`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gromov_conj6a_psc_dirac.py`, `-W error`, 82 exact Chern-character/Lichnerowicz/A-hat/spinor checks, sha256 `4568a1aa0b8f8a163d1c8a124bd59f7c2e251d79452c0edd2df39bfef445b84e`) + Lean 4.36.0 (`GromovConj6aPscDirac.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4568a1aa0b8f8a163d1c8a124bd59f7c2e251d79452c0edd2df39bfef445b84e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Resolution of Gromov's Conjecture 6a (`Theorem thm:main`): obstructs complete metrics of uniformly positive scalar curvature (`Scal >= sigma > 0`) under both `(K)` escaping infinite relative `K`-area and `(H)` escaping `h_i in H^2(X^o, X^o \setminus X_i^o; R)` with `h_i^k != 0` trivialized on `\tilde{X}^o`.
- Bass-Serre & relative Dirac localization (`Section sec:analytic`, `Appendix app:common-cover`): constructs common spin covers identifying twisting connections outside `C_i` while pushing `dist(C_i, dM_i) -> infty`.
- Quantitative analytic input: curvature scaling `eps * d alpha_i` beats the Lichnerowicz `Scal/4 >= sigma/4` gap on arbitrarily large necks, forcing the relative characteristic integral to vanish.
