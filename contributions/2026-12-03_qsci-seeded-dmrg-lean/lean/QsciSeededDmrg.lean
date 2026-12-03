/-!
# QSCI-Seeded DMRG: Rayleigh-Ritz Variational Bracket & Seeding Gain (arXiv:2612.03802)
Original paper: Yuya O. Nakagawa, Soichiro Nishio, and Wataru Mizukami,
*QSCI-Seeded DMRG: Initializing Density Matrix Renormalization Group Calculations
with Quantum-Selected Configuration Interaction Wave Functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rayleigh-Ritz variational energy bracket: for eigenvalues `E0 <= E1` and
   arbitrary amplitudes `c0, c1 : Int`,
   `E0 * (c0^2 + c1^2) <= E0 * c0^2 + E1 * c1^2 <= E1 * (c0^2 + c1^2)`.
2. Universal QSCI-seeding initial energy lowering: when QSCI seeding increases ground-state
   weight (`w_rand < w_qsci`) across a positive spectral gap (`E0 < E1`), the exact
   variational energy drops by `(w_qsci - w_rand) * (E1 - E0) > 0`.
3. Zero-axiom `[]` random-MPS (`1/4`) vs QSCI-seeded (`9/10`) DMRG energy kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem rayleigh_ritz_variational_bracket_universal (E0 E1 c0 c1 : Int)
    (hE : E0 ≤ E1) :
    E0 * (c0 * c0 + c1 * c1) ≤ E0 * (c0 * c0) + E1 * (c1 * c1) ∧
    E0 * (c0 * c0) + E1 * (c1 * c1) ≤ E1 * (c0 * c0 + c1 * c1) := by
  have hc0 : 0 ≤ c0 * c0 := sq_nonneg c0
  have hc1 : 0 ≤ c1 * c1 := sq_nonneg c1
  have hlo : E0 * (c1 * c1) ≤ E1 * (c1 * c1) := Int.mul_le_mul_of_nonneg_right hE hc1
  have hhi : E0 * (c0 * c0) ≤ E1 * (c0 * c0) := Int.mul_le_mul_of_nonneg_right hE hc0
  rw [Int.mul_add, Int.mul_add]
  exact ⟨by omega, by omega⟩

theorem qsci_seeding_energy_lowering_universal (D E0 E1 wr wq : Int)
    (hgap : E0 < E1) (hw : wr < wq) :
    (wr * E0 + (D - wr) * E1) - (wq * E0 + (D - wq) * E1) = (wq - wr) * (E1 - E0) ∧
    wq * E0 + (D - wq) * E1 < wr * E0 + (D - wr) * E1 := by
  have hid : (wr * E0 + (D - wr) * E1) - (wq * E0 + (D - wq) * E1) =
      (wq - wr) * (E1 - E0) := by
    rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have hpos : 0 < (wq - wr) * (E1 - E0) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

theorem qsci_seeded_dmrg_variational_kernel :
    ((18 : Int) * (-5) + (20 - 18) * 3 = -84) ∧
    ((5 : Int) * (-5) + (20 - 5) * 3 = 20) ∧
    ((20 : Int) - (-84) = (18 - 5) * (3 - (-5))) :=
  ⟨rfl, rfl, rfl⟩

#print axioms rayleigh_ritz_variational_bracket_universal
#print axioms qsci_seeding_energy_lowering_universal
#print axioms qsci_seeded_dmrg_variational_kernel
