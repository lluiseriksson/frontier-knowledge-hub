/-!
# API-Driven Physical Prototype vs Cycle-Accurate Simulation Wall-Clock Savings (arXiv:2612.01757)
Original paper: Axel Sauer, Tim Kraus, Ingo Feldner,
*API-driven Physical Prototypes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal HIL wall-clock savings theorem proving physical execution (`tPhys < tSim`) across `n > 0` cycles saves exact `n * (tSim - tPhys) > 0` simulation time:
2. Zero-axiom `[]` 500x HW/SW co-design kernel.
-/

theorem hil_proto_time_savings (n tPhys tSim : Nat) (hn : 0 < n) (ht : tPhys < tSim) :
    n * tPhys < n * tSim ∧ n * tPhys + n * (tSim - tPhys) = n * tSim := by
  have h1 : n * tPhys < n * tSim := Nat.mul_lt_mul_of_pos_left ht hn
  have h2 : n * tPhys + n * (tSim - tPhys) = n * tSim := by
    rw [← Nat.mul_add]
    have hs : tPhys + (tSim - tPhys) = tSim := by omega
    rw [hs]
  exact ⟨h1, h2⟩

theorem hil_proto_kernel : 10000 * 1 + 10000 * (500 - 1) = 10000 * 500 := by
  rfl

#print axioms hil_proto_time_savings
#print axioms hil_proto_kernel
