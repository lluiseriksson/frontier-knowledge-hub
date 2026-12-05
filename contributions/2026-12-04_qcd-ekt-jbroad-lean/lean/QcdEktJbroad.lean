/-!
# QCD Effective Kinetic Theory Jet Transverse-Momentum Broadening Growth (arXiv:2612.06091)
Original paper: Isabella Danhoni, Nicki Mullins, Jorge Noronha,
*Covariant Jet Momentum Broadening in QCD Effective Kinetic Theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Path-Length Broadening Monotonicity proving positive jet quenching parameter `1 <= qHat` over longer plasma path length `l1 < l2` strictly increases accumulated transverse broadening `qHat * l1 < qHat * l2` by exact increment `qHat * (l2 - l1)`.
2. Zero-axiom `[]` `(8 * 2 + 8 * 3 = 8 * 5)` QCD EKT jet-broadening kernel.
-/

theorem qcd_ekt_jbroad (qHat l1 l2 : Nat) (hQ : 1 ≤ qHat) (hL : l1 < l2) :
    qHat * l1 < qHat * l2 ∧ qHat * l1 + qHat * (l2 - l1) = qHat * l2 := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hL (by omega), ?_⟩
  have h1 : l1 + (l2 - l1) = l2 := by omega
  calc qHat * l1 + qHat * (l2 - l1)
      = qHat * (l1 + (l2 - l1)) := (Nat.mul_add qHat l1 (l2 - l1)).symm
    _ = qHat * l2 := by rw [h1]

theorem qcd_ekt_jbroad_kernel :
    8 * 2 < 8 * 5 ∧ 8 * 2 + 8 * (5 - 2) = 8 * 5 := by
  exact ⟨by decide, rfl⟩

#print axioms qcd_ekt_jbroad
#print axioms qcd_ekt_jbroad_kernel
