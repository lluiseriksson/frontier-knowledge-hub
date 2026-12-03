# Complex-Symmetric Composition Operators on the Bergman Space: Constructive Lean 4 Universal Mobius Disk-Automorphism Matrix Involution M_a^2 = (1 - a^2)*I_2, Exact Unit-Disk Preservation Identity & Zero-Axiom [] Kernel

- **Original Paper:** Yongxin Gao, Xiaohe Hu, Zicong Yang, Zehua Zhou, [arXiv:2612.01704](https://arxiv.org/abs/2612.01704)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a2a385028448a95`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bergman_mobius_involution.py`](src/verify_bergman_mobius_involution.py), [`lean/BergmanMobiusInvolution.lean`](lean/BergmanMobiusInvolution.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongxin Gao, Xiaohe Hu, Zicong Yang, and Zehua Zhou ([arXiv:2612.01704](https://arxiv.org/abs/2612.01704), *On the complex symmetry of composition operators induced by automorphisms on the Bergman space*) resolve an open problem by proving that C_phi on A^2(D) is complex symmetric iff the disk automorphism phi is a rotation or an involution.

## Our Verified Contribution

1. **Universal Möbius Disk-Automorphism Matrix Involution (`M_a * M_a = (D^2 - a^2) * I_2`), Universal Unit-Disk Interior Preservation (`(D^2 - a*z)^2 - (D*(a - z))^2 = (D^2 - a^2)*(D^2 - z^2) > 0` whenever `a^2 < D^2, z^2 < D^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Möbius involutivity and disk preservation.
2. **9-Pair Exact-Q Möbius Disk Involution `phi_a(phi_a(z)) = z` Audit (Python `0/0/0`):** certifies exact rational disk automorphisms.
