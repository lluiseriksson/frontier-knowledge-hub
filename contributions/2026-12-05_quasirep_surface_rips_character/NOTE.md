# Classifying Quasi-Representations of Groups via Equivariant K-Theory Characters (arXiv:2610.17196)

- **Authors:** Shmuel Weinberger, Jianchao Wu, Guoliang Yu
- **Core Results:**
  - **Character Isomorphism (`Cor cor:amenable-character`, `Thm thm:main-quantitative`, `Thm thm:main-beyond`, `Thm thm:main-QD-LP`):** Constructs the character `chi: QR(G) -> varprojlim_d K_G^0(P_d(G)) = K_G^0(EG)` via averaging into a canonical equivariant bundle and proves it is an isomorphism (with quantitative `(F, eps) <-> d` Rips-scale bounds) for amenable groups, QR-quasidiagonal Haagerup groups, and groups whose `C^*_{max}(G)` is quasidiagonal with the lifting property (amenable, free, closed orientable surface groups `Gamma_g`, `g >= 2`).
  - **Surface Group `(dim q, winding)` Classification (`Thm thm:main-surface`, `Cor cor:surface-character-classification`):** Identifies `QR(Gamma_g) ~= K^0(Sigma_g) ~= Z^2` via explicit coordinates `(dim q, (1/(2 pi i)) Tr log Prod_{j=1}^g [q(a_j), q(b_j)])`, with non-zero higher Chern character providing an obstruction to genuine representations.
- **Verification:** `verify_quasirep_surface_rips_character.py` + `QuasirepSurfaceRipsCharacter.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
