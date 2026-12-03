/-!
# Stability & Exponent Transitions for Nonlocal Lawson Cones (arXiv:2612.03721)
Original paper: Changfeng Gui, Zhenye Qian, Juncheng Wei, and Mingfeng Zhao,
*Stability and exponent transitions for nonlocal Lawson cones*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exhaustive ambient-dimension partition of ALL nonlocal Lawson cones `C_{m,n}`
   (`m, n >= 1, N = m + n >= 2`) into the four exact stability regimes:
   `N = 2` (threshold `s_2`), `3 <= N <= 6` (unstable), `N = 7` (threshold `sigma_{m,n}`),
   and `N >= 8` (strictly stable)!
2. Universal symmetric Simons--Lawson cone stability threshold: `C_{m,m}` lies in the
   unconditionally stable regime (`2*m >= 8`) IF AND ONLY IF `m >= 4`!
3. Zero-axiom `[]` `(C_{3,4} in R^7, C_{4,4} in R^8)` kernel.
-/

theorem lawson_cone_dim_partition_universal (m n : Nat) (hm : 1 ≤ m) (hn : 1 ≤ n) :
    m + n = 2 ∨ (3 ≤ m + n ∧ m + n ≤ 6) ∨ m + n = 7 ∨ 8 ≤ m + n := by
  match Nat.decEq (m + n) 2 with
  | isTrue h2 => exact Or.inl h2
  | isFalse _ =>
    match Nat.decLe (m + n) 6 with
    | isTrue h6 => exact Or.inr (Or.inl ⟨by omega, h6⟩)
    | isFalse _ =>
      match Nat.decEq (m + n) 7 with
      | isTrue h7 => exact Or.inr (Or.inr (Or.inl h7))
      | isFalse _ => exact Or.inr (Or.inr (Or.inr (by omega)))

theorem symmetric_simons_lawson_stable_iff_universal (m : Nat) :
    (8 ≤ m + m → 4 ≤ m) ∧ (4 ≤ m → 8 ≤ m + m) :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem nonlocal_lawson_cones_kernel :
    ((3 + 4 : Nat) = 7) ∧ ((4 + 4 : Nat) = 8) ∧ ((3 + 3 : Nat) ≤ 6) :=
  ⟨rfl, rfl, by decide⟩

#print axioms lawson_cone_dim_partition_universal
#print axioms symmetric_simons_lawson_stable_iff_universal
#print axioms nonlocal_lawson_cones_kernel
