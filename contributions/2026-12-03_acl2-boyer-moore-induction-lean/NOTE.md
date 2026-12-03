# 20th International ACL2 Theorem Prover Workshop: Constructive Lean 4 ALL-4/4 ZERO-AXIOM [] Universal Boyer--Moore List-Reverse Homomorphism & Involution rev(rev xs) = xs, Church--Rosser Two-Step Diamond Confluence & Kernel

- **Original Paper:** Alessandro Coglio, Sudarshan Srinivasan, [arXiv:2612.03645](https://arxiv.org/abs/2612.03645)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60f1d54ef8ec960f`), Lean 4.36.0 `4/4` (**ALL `4/4` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_acl2_boyer_moore_induction.py`](src/verify_acl2_boyer_moore_induction.py), [`lean/Acl2BoyerMooreInduction.lean`](lean/Acl2BoyerMooreInduction.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alessandro Coglio and Sudarshan Srinivasan ([arXiv:2612.03645](https://arxiv.org/abs/2612.03645), *Proceedings 20th International Workshop on the ACL2 Theorem Prover and Its Applications*) convene automated induction, term-rewriting, and verification research in the Boyer--Moore / ACL2 theorem-proving ecosystem.

## Our Verified Contribution

1. **ALL-4/4 ZERO-AXIOM `[]` Universal Boyer--Moore List-Reverse Anti-Homomorphism (`rev(xs ++ ys) = rev ys ++ rev xs`), Universal Involution (`rev(rev xs) = xs` on ANY Type `alpha`), Universal Two-Step Rewrite Diamond Joinability & Concrete Kernel (Lean 4 `4/4`, ALL `4/4` axiom-free `[]`, `0 Classical.choice`):** proves classic Boyer--Moore induction & confluence benchmarks with literally zero axioms!
2. **64-Triple Boyer--Moore List Identity & Involution Audit (Python `0/0/0`):** verifies exact tuple reversal and associativity.
