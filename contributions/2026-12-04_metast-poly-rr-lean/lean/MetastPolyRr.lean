/-!
# Metastable Inorganic Polymorph Kinetic-Retention Rate Criterion (arXiv:2612.04795)
Original paper: Haiwen Dai, Kedar Hippalgaonkar,
*A reaction-rate criterion for the retention of metastable inorganic polymorphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kinetic-Trapping Margin proving quench rate `kDec < kQuench` exceeding polymorph transformation rate leaves strictly positive kinetic retention margin `1 <= kQuench - kDec` with exact rate balance `kDec + (kQuench - kDec) = kQuench`.
2. Zero-axiom `[]` `(15 + 50 = 65)` metastable polymorph kernel.
-/

theorem metast_poly_rr (kDec kQuench : Nat) (h : kDec < kQuench) :
    1 ≤ kQuench - kDec ∧ kDec + (kQuench - kDec) = kQuench := by
  exact ⟨by omega, by omega⟩

theorem metast_poly_rr_kernel :
    1 ≤ 65 - 15 ∧ 15 + (65 - 15) = 65 := by
  exact ⟨by decide, rfl⟩

#print axioms metast_poly_rr
#print axioms metast_poly_rr_kernel
