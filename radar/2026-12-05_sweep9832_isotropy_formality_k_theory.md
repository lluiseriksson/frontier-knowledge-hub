# Sweep #9832 — Isotropy Formality of G/K via Smoothness of Representation Restriction (`arXiv:2609.00448`, Cycle #725)

- **Date:** 2026-12-05
- **Paper:** *Equivariant formality and representation theory*, `arXiv:2609.00448` (`Equivariant K-Theory, Lie Group Representation Rings & Rational Formality`)
- **Contribution:** [#9448 — `contributions/2026-12-05_isotropy_formality_k_theory/NOTE.md`](../contributions/2026-12-05_isotropy_formality_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9862` | **Lemma ID:** `LEM-2026-12-05-333316084`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_isotropy_formality_k_theory.py`, `-W error`, 23 exact Weyl-polynomial/PSU(3)-Jacobian/Chevalley/Leibniz checks, sha256 `a8a6fe9aa3da95db244538792241f05731695fa9fcc1eabf8fddb795e3035316`) + Lean 4.36.0 (`IsotropyFormalityKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a8a6fe9aa3da95db244538792241f05731695fa9fcc1eabf8fddb795e3035316`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Regularity without torsion-free `pi_1(G)` (`Theorem rep`): proves `(G, K)` is isotropy formal iff `i^* R(G; Q)` is regular at `i^* I(G; Q)`, correcting Hodgkin's claim by verifying `R(PSU(3); Q)` is smooth at its augmentation ideal.
- Circle & corank-1 classifications (`Theorems circle, invtpoly, corank1`): shows `(G, S^1)` is isotropy formal iff every `G`-rep is `S^1`-self-dual, and classifies corank-1 pairs for all simple compact `G` (`Phi_L not in (f_1..f_n)^2`; empty for `F_4, E_6, E_7, E_8`).
- Equivariant `K`-theoretic index pairing (`Theorem indexthry`): characterizes isotropy formality of `(G, S)` via `pi_*(a * b) not in I(S; Q)` with `b in Lambda^{rk G - rk S} L_S`.
