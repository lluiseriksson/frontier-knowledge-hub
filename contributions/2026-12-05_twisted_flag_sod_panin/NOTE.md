# Semiorthogonal Decompositions for Families of Twisted Flag Varieties (arXiv:2609.05203)

- **Authors:** Alexey Ananyevskiy (LMU München), Alexander Samokhin (Universität Bielefeld)
- **Core Results:**
  - **General SOD for Twisted Generalized Flag Bundles (`Theorem thm:twisted_flags_intr`):** For any quasi-split semisimple group `G` over a field `k`, parabolic subgroup `P <= G`, and right `G`-torsor `E -> S` over smooth `S`, constructs an `S`-linear semiorthogonal decomposition `D^b(E / P) = <D^b(S, A_1), ..., D^b(S, A_n)>` with explicit sheaves of separable Tits algebras `A_i`.
  - **Refined Cases & Index Formulas:** When `G` is split simply connected, `D_i ~= D^b(S)` with `n = [W(G) : W(P)]`; when `G` is simply connected, `D_i ~= D^b(S_{k_i})` with `sum [k_i : k] = [W(G) : W(P)]`; when `G` is split, `A_i` are Azumaya algebras (`n = [W(G) : W(P)]`).
  - **Categorification of Panin's Theorem & Representation SOD (`Corollary cor:Panin`, `Theorem thm:rep_intr`):** Specializing to `S = Spec k` categorifies Panin's K-motive formula `K(X) ~= bigoplus K(A_i)`, deduced by base-change along `S -> BG` from a universal SOD `D^b(rep P) = <D^b(A_1-rep G), ..., D^b(A_n-rep G)>`.
- **Verification:** `verify_twisted_flag_sod_panin.py` + `TwistedFlagSodPanin.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).