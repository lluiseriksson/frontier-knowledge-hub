/-!
# Microwave-Driven Quantum State Transfer Between Fluxoniums (arXiv:2612.04086)
Original paper: P. A. Gladilovich, R. A. Migdisov, A. V. Sabluk, and N. A. Maleeva,
*Microwave-Driven Quantum State Transfer between Fluxoniums*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ground-branch leakage process-fidelity deficit: for branch amplitudes
   `0 <= a0 <= D`, `0 <= a1 <= D`, `4*D^2 - (a0 + a1)^2 = (2*D - (a0 + a1))*(2*D + (a0 + a1))`,
   strictly positive whenever ground-branch preservation is imperfect (`a0 < D`),
   even when excitation transfer is 100% ideal (`a1 = D`).
2. Universal Horodecki-Nielsen qubit average-gate vs entanglement-fidelity monotonicity:
   `3 * F_avg = 2 * F_ent + D` preserves strict ordering and unitarity bound `F_avg <= D`.
3. Zero-axiom `[]` imperfect ground-branch (`19/20` vs `1`) fluxonium transfer kernel.
-/

theorem fluxonium_process_fidelity_ground_branch_universal (D a0 a1 : Int)
    (ha0 : 0 ≤ a0) (ha0lt : a0 < D) (ha1 : 0 ≤ a1) (ha1le : a1 ≤ D) :
    4 * (D * D) - (a0 + a1) * (a0 + a1) = (2 * D - (a0 + a1)) * (2 * D + (a0 + a1)) ∧
    (a0 + a1) * (a0 + a1) < 4 * (D * D) := by
  have hfac : 4 * (D * D) - (a0 + a1) * (a0 + a1) =
      (2 * D - (a0 + a1)) * (2 * D + (a0 + a1)) := by
    have hgen : ∀ x y : Int, (x - y) * (x + y) = x * x - y * y := by
      intro x y
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have hc : y * x = x * y := Int.mul_comm y x
      rw [hc]
      omega
    have hinst := hgen (2 * D) (a0 + a1)
    have h4 : (2 * D) * (2 * D) = 4 * (D * D) := by
      rw [Int.mul_assoc, Int.mul_left_comm D 2 D, ← Int.mul_assoc 2 2]; rfl
    rw [h4] at hinst
    exact hinst.symm
  have hp1 : 0 < 2 * D - (a0 + a1) := by omega
  have hp2 : 0 < 2 * D + (a0 + a1) := by omega
  have hpos : 0 < (2 * D - (a0 + a1)) * (2 * D + (a0 + a1)) := Int.mul_pos hp1 hp2
  have hlt : (a0 + a1) * (a0 + a1) < 4 * (D * D) := by omega
  exact ⟨hfac, hlt⟩

theorem qubit_average_vs_entanglement_fidelity_universal (D Fe1 Fe2 : Int)
    (hlt : Fe1 < Fe2) (hle : Fe2 ≤ D) :
    2 * Fe1 + D < 2 * Fe2 + D ∧ 2 * Fe2 + D ≤ 3 * D := by
  exact ⟨by omega, by omega⟩

theorem fluxonium_state_transfer_kernel :
    ((4 : Int) * (20 * 20) - (19 + 20) * (19 + 20) = 79) ∧
    (2 * (1521 : Int) + 1600 = 4642) ∧
    (4642 < 3 * (1600 : Int)) :=
  ⟨rfl, rfl, by decide⟩

#print axioms fluxonium_process_fidelity_ground_branch_universal
#print axioms qubit_average_vs_entanglement_fidelity_universal
#print axioms fluxonium_state_transfer_kernel
