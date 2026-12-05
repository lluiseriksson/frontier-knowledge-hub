# Equivariant Affineness in Elliptic Cohomology & Equivariant TMF (arXiv:2610.39583)

- **Authors:** Jack Morgan Davies, Sil Linskens, Leonard Tokic
- **Core Results:**
  - **Universal Equivariant Affineness (`Theorem A`):** For any finite product `G = prod U(n_i) x prod SU(n_j) x prod Sp(n_k)`, the equivariant global sections functor `Gamma_G(E_G, -) : QCoh(E_G) -> Mod_{TMF_G}(Sp_G)` on the universal Gepner-Meier stack `E_G` over `M_Ell^{ori}` is a symmetric monoidal equivalence, even though `QCoh(E)` fails to be nonequivariantly `0`-affine (`Remark`: `e^*[n]_*` adds `n^2` summands).
  - **Arbitrary Base & Real Smooth Tate K-Theory (`Theorem B`):** Relative equivalence `p_{*, G} : QCoh(E_G) -> Mod_{p_{*,G} O_{E_G}}(QCoh_G(M))` over any spectral stack `M`, specializing to `QCoh(T_G) -> Mod_{KO((q))_G}(Sp_G)` and integral Künneth equivalences for `TMF_{G x K}`.
- **Verification:** `verify_equivariant_affineness_elliptic_tmf.py` + `EquivariantAffinenessEllipticTmf.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
