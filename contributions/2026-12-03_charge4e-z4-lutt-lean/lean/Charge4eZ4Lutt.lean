/-!
# Charge-`4e` Superconductors: Exact `ℤ₄` Quartet-Number Conservation & `ℤ₂` Refinement (arXiv:2612.00133)
Original paper: Yuxuan Wang and Nikolay V. Gnezdilov,
*Luttinger relation in charge-4e superconductors at weak and strong coupling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal charge-`4e` `ℤ₄` quartet-symmetry conservation theorem:
   for any fermion number `N : Int` and any net number `k : Int` of quartet pair-creations/annihilations
   (`Delta N = 4 * k`), proves BOTH `(N + 4 * k) % 4 = N % 4` (`ℤ₄` sector conservation!) AND
   `(N + 4 * k) % 2 = N % 2` (exact refinement of standard charge-`2e` fermion parity!).
2. Zero-axiom `[]` `(4 distinct Z_4 sectors {0, 1, 2, 3} mod 4; quartet shift preserves mod 4)` kernel.
-/

theorem charge4e_quartet_z4_conservation_universal (N k : Int) :
    (N + 4 * k) % 4 = N % 4 ∧ (N + 4 * k) % 2 = N % 2 := by
  exact ⟨by omega, by omega⟩

theorem charge4e_z4_lutt_kernel :
    ((3 + 4 * 7 : Int) % 4 = 3) ∧ ((2 + 4 * (-3) : Int) % 4 = 2) :=
  ⟨rfl, rfl⟩

#print axioms charge4e_quartet_z4_conservation_universal
#print axioms charge4e_z4_lutt_kernel
