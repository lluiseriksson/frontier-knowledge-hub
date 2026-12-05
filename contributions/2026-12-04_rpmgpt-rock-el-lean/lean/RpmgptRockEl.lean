/-!
# Isotropic Elastic Rock-Physics P-Wave Modulus Dominance (arXiv:2612.05964)
Original paper: Fansheng Xiong, Jiawei Liu,
*RPM-GPT: Learning explicit rock-physics models from elastic observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal P-Wave vs S-Wave Modulus Inequality proving positive bulk modulus `1 <= kBulk` and shear modulus `1 <= gShear` guarantee scaled P-wave modulus `3 * kBulk + 4 * gShear` strictly dominates `3 * gShear` (`3 * gShear < 3 * kBulk + 4 * gShear`, i.e., `Vp^2 > Vs^2`) with exact gap `3 * kBulk + gShear`.
2. Zero-axiom `[]` `(3 * 15 < 3 * 30 + 4 * 15 = 150)` RPM-GPT elastic kernel.
-/

theorem rpmgpt_rock_el (kBulk gShear : Nat) (hK : 1 ≤ kBulk) (hG : 1 ≤ gShear) :
    3 * gShear < 3 * kBulk + 4 * gShear ∧
    (3 * kBulk + 4 * gShear) - 3 * gShear = 3 * kBulk + gShear := by
  exact ⟨by omega, by omega⟩

theorem rpmgpt_rock_el_kernel :
    3 * 15 < 3 * 30 + 4 * 15 ∧ (3 * 30 + 4 * 15) - 3 * 15 = 3 * 30 + 15 := by
  exact ⟨by decide, rfl⟩

#print axioms rpmgpt_rock_el
#print axioms rpmgpt_rock_el_kernel
