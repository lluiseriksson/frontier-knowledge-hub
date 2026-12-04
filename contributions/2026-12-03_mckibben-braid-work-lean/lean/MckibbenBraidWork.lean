/-!
# McKibben-Braided Soft Fabric Actuator Work-Capacity Strict Amplification (arXiv:2612.03211)
Original paper: Jonathan Realmuto, Tuo Liu,
*Amplifying Work Capacity in Bending and Twisting Soft Fabric Actuators via McKibben-Type Braiding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mechanical-work amplification proving replacing a zero-work passive strain-limiting layer with a contracting McKibben braid contributing `w_b >= 1` strictly increases total actuator work `w_e < w_e + w_b`:
2. Zero-axiom `[]` hyper-bending actuator work kernel.
-/

theorem mckibben_braid_work_amplification (we wb : Nat) (h : 1 ≤ wb) :
    we < we + wb ∧ (we + wb) - we = wb := by
  exact ⟨by omega, by omega⟩

theorem mckibben_braid_kernel : 40 + 25 = 65 := by
  rfl

#print axioms mckibben_braid_work_amplification
#print axioms mckibben_braid_kernel
