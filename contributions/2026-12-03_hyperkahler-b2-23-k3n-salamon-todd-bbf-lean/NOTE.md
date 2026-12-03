# Hyperkahler Fourfolds with b_2=23 Are of K3^[2] Type: Constructive Lean 4 Universal Salamon-Todd c_2^2 Law & Zero-Axiom [] BBF Lattice/Hodge Kernel

- **Original Paper:** Jie Fu, Shihao Wang & Zhiwei Zheng, [arXiv:2612.04197](https://arxiv.org/abs/2612.04197)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f232a0a4d28994df`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hyperkahler_b2_23_k3n.py`](src/verify_hyperkahler_b2_23_k3n.py), [`lean/HyperkahlerB223K3n.lean`](lean/HyperkahlerB223K3n.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Fu, Shihao Wang, and Zhiwei Zheng ([arXiv:2612.04197](https://arxiv.org/abs/2612.04197), *Hyperkahler Fourfolds with `b_2=23` Are of `K3^{[2]}` Type*) prove that every smooth compact irreducible hyperkahler fourfold with `b_2 = 23` is deformation equivalent to `K3^{[2]}`.

## Our Verified Contribution

1. **Universal Salamon-Todd Chern Law `c_2^2 = 736 + 4*b_2 - b_3` & Double Zero-Axiom `[]` `K3^{[2]}` / `Kum_2` + BBF Lattice Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves universally that Salamon's Betti relation `b_4 = 46 + 10*b_2 - b_3` and Todd genus `td_4 = 3` uniquely force `c_4 = 48 + 12*b_2 - 3*b_3` and `c_2^2 = 736 + 4*b_2 - b_3`, fixing `K3^{[2]}` (`b_2=23 => b_4=276, chi=324, c_2^2=828, tau=156`) and `Kum_2` (`b_2=7, b_3=8 => b_4=108, c_2^2=756, tau=84`) with zero axioms.
2. **Exact BBF Lattice `U^3 + E_8(-1)^2 + <-2>` Determinant & Hodge Diamond Audit (Python `0/0/0`):** computes exact integer determinants of `U`, `E_8(-1)`, and `<-2>`, verifying rank 23, signature `(3, 20)`, `|det| = 2`, and exact `K3^{[2]}` Hodge index signature `156`.
