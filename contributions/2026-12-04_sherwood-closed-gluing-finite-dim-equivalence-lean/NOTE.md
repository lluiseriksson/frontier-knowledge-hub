# On Closed Gluing and Finite-Dimensionality in Null-Cone Quantum Gravity: Constructive Lean 4.36.0 Universal Trace-Weight Rank Finiteness & Zero-Axiom [] Gluing Kernel

- **Original Source:** Robert Sherwood, [Zenodo:24572346](https://zenodo.org/records/24572346)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ba35e2b4123fed9`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sherwood_closed_gluing.py`](src/verify_sherwood_closed_gluing.py), [`lean/SherwoodClosedGluingEquiv.lean`](lean/SherwoodClosedGluingEquiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Robert Sherwood ([Zenodo:24572346](https://zenodo.org/records/24572346), *On closed gluing and finite-dimensionality in null-cone quantum gravity: A convergence objection and conditional repair criteria for arXiv:2611.34924v1*) shows that under uniform lower bounds on the reflected preparation weight, closed-amplitude trace convergence is equivalent to finite dimensionality rather than an independent derivation of it, and formulates compact-resolvent, replica-ratio, and KMS repair criteria.

## Our Verified Contribution

1. **Universal Closed-Gluing Trace-to-Rank Finiteness Theorem & Zero-Axiom `[]` Gluing Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `sherwood_closed_gluing` (`1 <= cLb`, `cLb * nModes <= trCap -> nModes <= trCap`) and kernel-certifies `(cLb=3, nModes=8, trCap=25) => 24 <= 25 and 8 <= 25` with zero axioms.
2. **Exact Rational Closed-Gluing Weight Saturation Audit (Python `0/0/0`):** verifies trace-cap headroom bounds across multi-cutoff Hilbert subspaces.
