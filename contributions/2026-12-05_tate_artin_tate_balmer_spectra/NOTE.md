# Tate and Artin-Tate Motivic Tensor-Triangular Geometry (arXiv:2610.40806)

- **Core Results:**
  - **Theorem A & Corollary B:** For any field `k` and prime `p != char(k)`, the comparison map `Spc(DTM_gm(k; F_p)) -> Spec^h(H^{*,*}_M(k; F_p))` is a homeomorphism: for `p` odd or `k` non-formally-real it is the 2-point Sierpinski space, while for `p = 2` and `k` formally real it has points `<0>`, `P_et`, and `P^alpha, P^alpha_et` (`alpha in Sper(k)`) partitioned into closed `V(tau)` and open `D(tau)` homeomorphic to `Spec^h(K_*^M(k)/p)` via the Milnor weight structure `H^T = add(1(n)[n])` and rigid étale localization.
  - **Theorem D & Corollary E:** `Spc(DATM_gm(k; F_p))` glues the closed Artin spectrum `Spc(DAM_gm(k; F_p))` to the open punctured Tate spectrum `Spc(DTM_gm(k; F_p)) \ {<0>}` along algebraic/real closure specializations (`P_et ~> a_{k_bar}`, `P^alpha ~> a_{k_alpha}`, `P^alpha_et ~> Q in closure{b_alpha}`), and the punctured Tate spectrum embeds openly into `Spc(DM_gm(k; F_p))`.
- **Verification:** `verify_tate_artin_tate_balmer_spectra.py` + `TateArtinTateBalmerSpectra.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
