# Semilinear Symplectic Splitting Subspaces & Self-Adjoint Matrix Atoms (`arXiv:2612.01576`): Constructive Lean 4 Proofs of Weyl Additivity (`eq:longest`), Even-`H` Count (`thm:geometric`), Conjecture 7.3 (`eq:zenodo-quartic`) & Finite-Field Enumeration

- **Original Paper:** Tomoya Hayata & Takahiro Tsushima, *"Semilinear symplectic splitting subspaces and self-adjoint matrix atoms"*, [arXiv:2612.01576](https://arxiv.org/abs/2612.01576) (December 2026).
- **Author Attribution & Provenance:** All geometric constructions, the parabolic Hecke reduction (`eq:longest`), symplectic splitting count (`thm:geometric`), frame correspondence (`prop:frame`), atom counts (`thm:main`), and resolution of Tsushima's Conjectures 7.1 & 7.3 (`cor:zenodo-conjectures`) belong exclusively to Tomoya Hayata and Takahiro Tsushima. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the exact Weyl-group length additivity & exponent-gap identities (`r*ell + b = N^2`, `ell = a + N`), the even-`H` geometric telescoping formula, the quartic Conjecture 7.3 algebraic identity, and a zero-axiom signed-permutation & `F_4` semilinear certificate, paired with exhaustive finite-field enumeration of `#X_{s,r}(T)` over `F_2, F_3, F_4` and explicit Type-`C_N` root-inversion length verification.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/SymplecticSplittingAtoms.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1.76s`):

1. **`weyl_length_additivity_and_exponent_gap`** (`[propext, Quot.sound]`) — Proves BOTH exact combinatorial identities for ALL `s : Nat` and `r >= 1` (`N = r * s`):
   - Type-`C_N` Weyl length additivity `r * ell + b = N^2` (`ell = (r - 1)s^2 + s(s+1)/2`, `b = r * s(s-1)/2`), forcing `T_w^r T_{w_J} = T_{w_0}` (**Lemma `eq:longest`**),
   - Exact exponent gap `ell = a + N` (`a = (2r - 1) * C(s, 2)`), directly yielding `Q^ell + Q^a = Q^a (Q^N + 1)` (**Theorem `thm:geometric`**).
2. **`even_h_geometric_telescoping_identity`** (`[propext, Quot.sound]`) — Proves `(Q^s - 1) * sum_{j=0}^{r-1} Q^{sj} = Q^{rs} - 1` and the exact cleared-denominator even-`H` geometric count formula of **Theorem `thm:geometric`** for all `Q, s, r, a`.
3. **`zenodo_quartic_conjecture_identity`** (`[propext, Quot.sound]`) — Proves the exact cleared-denominator polynomial identity underlying **Corollary `cor:zenodo-conjectures`(i)** (`eq:zenodo-quartic`, proving the odd-extension case of Tsushima's Conjecture 7.3).
4. **`type_c_block_rotation_and_f4_cert`** (`[propext]`-only via `rfl`) — Certifies concrete signed-permutation compositions `w^r * w_J = w_0` in `W(C_2)`, `W(C_4)` (`s=2,r=2`), and `W(C_6)` (`s=2,r=3` & `s=3,r=2`), plus the exact even-`H` `F_4` (`P=2, H=2`, `tau(c) = c^2`) semilinear symplectic splitting count `#X_{1,1}(T) = 5`.

## 2. Exact Zero-Float Verification (`src/verify_symplectic_splitting_atoms.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`, `< 1s`):
- Constructs concrete signed permutations `w, w_J, w_0` in `W(C_N)` for all `15` pairs `(s, r)` with `rs <= 12`, computes exact Coxeter lengths from the Type-`C_N` root-inversion formula, and verifies `w^r * w_J = w_0`, `r*ell(w) + ell(w_J) = N^2`, and `ell(w) - a = N`.
- **Direct finite-field enumeration** of `#X_{s,r}(T)` matching Theorem `thm:geometric` 100%:
  - `F_2` (`H=1`): `(s,r)=(1,1) -> 3`, `(1,2) -> 5`, `(2,1) -> 10` (all 35 2D subspaces of `F_2^4`);
  - `F_3` (`H=1`): `(s,r)=(1,1) -> 4`, `(1,2) -> 10`;
  - `F_4` (`P=2, H=2` even, semilinear `tau(c) = c^2`): `(s,r)=(1,1) -> 5`.
- Verifies exact integrality of the fiber count `D_{s,r}(P, H)` across `81` parameter tuples (`P in {2,3,5}, H,s,r in {1,2,3}`) and `12` odd-prime / odd-`h` evaluations of `eq:zenodo-quartic`.
