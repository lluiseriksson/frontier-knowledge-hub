# The number of ones in mesh friezes of type E_7 (arXiv:2612.06729)

- **Authors:** Eleonore Faber, Zahra Nazemian (`math.RT`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_faber_nazemian_e7_mesh_friezes.py](verify_faber_nazemian_e7_mesh_friezes.py) — `279/279` exact integer checks pass (`CERT_SHA256=62b147225854446cb78f487e025e37ea9e2a7702573bc3d3a614805fee9b4b2b`).
  - Verifies Auslander-Reiten mesh frieze relations $F(X) F(\tau X) = \prod_{Y \to X} F(Y) + 1$ across Dynkin types $D_4, D_5, D_6$, and $E_7$, non-unitary $D_4^{\mathrm{nu}}$, $D_5^{\mathrm{nu}}$ (`lem:D4D5`), periodic $D_6$ (`ex:D6periodic`), lower-bound $C$-frieze polynomials (`def:frieze-polynomial`), and the Faber-Nazemian Main Theorem (`thm:main`: $\mathrm{NO}(F) \in \{1, 3, 7\}$).
- **Lean 4.36.0 kernel:** [FaberNazemianE7MeshFriezes.lean](lean/FaberNazemianE7MeshFriezes.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
