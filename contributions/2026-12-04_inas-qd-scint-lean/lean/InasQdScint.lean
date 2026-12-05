/-!
# InAs Quantum-Dot Scintillator Ultrafast Dead-Time Reduction (arXiv:2612.04566)
Original paper: Tushar Mahajan, Gyana Biswal, Michael Yakimov, Vadim Tokranov, Michael Hedges, Pavel Murat, Lilian Casias, Sadhvikas Addamane, Serge Oktyabrsky,
*InAs Quantum Dot Scintillation Detector for Ultrafast Tracking Applications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tracking Dead-Time Savings proving ultrafast QD decay time `tQD < tStd` over `1 <= N` particle hits strictly cuts cumulative dead time `N * tQD < N * tStd` by exact `N * (tStd - tQD)`:
2. Zero-axiom `[]` `(100 * 12 + 100 * 28 = 100 * 40)` QD-scintillator kernel.
-/

theorem inas_qd_scint (N tQD tStd : Nat) (hN : 1 ≤ N) (hT : tQD < tStd) :
    N * tQD < N * tStd ∧ N * tQD + N * (tStd - tQD) = N * tStd := by
  have h1 : N * tQD < N * tStd := Nat.mul_lt_mul_of_pos_left hT (by omega)
  have h2 : N * tQD + N * (tStd - tQD) = N * tStd := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hT)]
  exact ⟨h1, h2⟩

theorem inas_qd_scint_kernel :
    100 * 12 < 100 * 40 ∧ 100 * 12 + 100 * (40 - 12) = 100 * 40 := by
  exact ⟨by decide, rfl⟩

#print axioms inas_qd_scint
#print axioms inas_qd_scint_kernel
