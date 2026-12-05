# Sweep #9781 — Equivariant Affineness of Oriented Elliptic Curves and Equivariant TMF (`arXiv:2610.39583`, Cycle #674)

- **Date:** 2026-12-05
- **Paper:** *On equivariant affineness in elliptic cohomology*, `arXiv:2610.39583` (`Equivariant Homotopy & Spectral Algebraic Geometry / TMF`)
- **Contribution:** [#9397 — `contributions/2026-12-05_equivariant_affineness_elliptic_tmf/NOTE.md`](../contributions/2026-12-05_equivariant_affineness_elliptic_tmf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9811` | **Lemma ID:** `LEM-2026-12-05-333316033`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_equivariant_affineness_elliptic_tmf.py`, `-W error`, 191 exact Lie-dim/torsion/Kunneth checks, sha256 `68a835ac01350079f285beb0e37dc11dc5ca7aa6581309b57831db58e30a3a57`) + Lean 4.36.0 (`EquivariantAffinenessEllipticTmf.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `68a835ac01350079f285beb0e37dc11dc5ca7aa6581309b57831db58e30a3a57`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Universal & relative equivariant affineness (`Theorem A`, `Theorem B`): unites Mathew-Meier 0-affineness of `M_Ell^{ori}` and Mathew-Naumann-Noel affineness of `KU_G` to show `QCoh(E_G) ~ Mod_{TMF_G}(Sp_G)` for all products of `U(n)`, `SU(n)`, `Sp(n)`.
Non-0-affineness vs equivariant resolution (`Remark`): `QCoh(E)` fails to be `0`-affine because pulling `[n]_* O_E` back along `e` leaves `O^{oplus n^2}` summands, whereas `U(1)`-equivariance turns `n`-torsion `E[n]` into `(U(1)/C_n)_+` orbit generators.
Finite-group obstruction & tempered local systems (`Remark`): shows equivariant affineness fails for finite abelian `Z/n` (`n >= 2`), matching Konovalov-Prikhodko & Lurie's tempered local systems.
Arbitrary base & Kunneth spin-offs (`Theorem B`): specializes over the Tate stack `Spec KU((q)) // C_2` to `QCoh(T_G) ~ Mod_{KO((q))_G}(Sp_G)` and implies `Mod_{TMF_G} otimes_{Mod_TMF} Mod_{TMF_K} ~ Mod_{TMF_{GxK}}`.
