# Sweep #13407 — Sood-Xu (arXiv:2504.03969): Hermitian K-Theory GW & Stabilized L-Theory of Grassmannians (`arXiv:2504.03969`, Cycle #1185)

- **Date:** 2026-12-06
- **Paper:** *On the Hermitian K-theory of Grassmannians*, `arXiv:2504.03969` (`math.KT`)
- **Contribution:** [#12519 — `contributions/2026-12-06_sood_xu_hermitian_k_theory_grassmannians/NOTE.md`](../contributions/2026-12-06_sood_xu_hermitian_k_theory_grassmannians/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13437` | **Lemma ID:** `LEM-2026-12-06-333316544`
- **Verification:** **CLEAN PASS** — verify_sood_xu_hermitian_k_theory_grassmannians.py PASS 370/370 + SoodXuHermitianKGrassmann.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `88665d216642ea55735d20200f0dd762c3700ef69e286bf17a103a2079c502ea`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated all Young diagrams Y(k,l) (k,l <= 6) directly verifying 180-deg complement symmetry S(k,l) = C(floor(k/2)+floor(l/2), floor(k/2)) when kl even (else 0) and even A(k,l) = R(k,l) - S(k,l).
Verified Pascal and parity recurrences for R(k,l), S(k,l), and split-fibration rank conservation across all three GW/L spectrum branches up to n=10.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Young Pascal identities, odd-odd vanishing of S(k,l), even-even and even-odd reduction formulas, and split-fibration dimension balances.
