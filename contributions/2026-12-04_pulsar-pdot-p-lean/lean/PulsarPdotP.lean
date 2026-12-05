/-!
# Radio-Pulsar Surface Magnetic-Field Proxy P*Pdot Monotonicity (arXiv:2612.05387)
Original paper: I. F. Malov, M. A. Timirkeeva,
*On the Position of Radio Pulsars with High-Energy Emission in the $\dot{P}$--$P$ Diagram and Their Evolution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dipole Spin-Down Field Ordering proving for fixed positive period `1 <= p`, higher spin-down rate `pdot1 < pdot2` strictly raises dipole magnetic-field proxy `p * pdot1 < p * pdot2` (`B_s^2 ~ P * Pdot`) by exact gap `p * (pdot2 - pdot1)`.
2. Zero-axiom `[]` `(2 * 8 + 2 * 4 = 2 * 12)` pulsar Pdot-P kernel.
-/

theorem pulsar_pdot_p (p pdot1 pdot2 : Nat) (hP : 1 ≤ p) (hD : pdot1 < pdot2) :
    p * pdot1 < p * pdot2 ∧ p * pdot1 + p * (pdot2 - pdot1) = p * pdot2 := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hD (by omega), ?_⟩
  have h1 : pdot1 + (pdot2 - pdot1) = pdot2 := by omega
  calc p * pdot1 + p * (pdot2 - pdot1)
      = p * (pdot1 + (pdot2 - pdot1)) := (Nat.mul_add p pdot1 (pdot2 - pdot1)).symm
    _ = p * pdot2 := by rw [h1]

theorem pulsar_pdot_p_kernel :
    2 * 8 < 2 * 12 ∧ 2 * 8 + 2 * (12 - 8) = 2 * 12 := by
  exact ⟨by decide, rfl⟩

#print axioms pulsar_pdot_p
#print axioms pulsar_pdot_p_kernel
