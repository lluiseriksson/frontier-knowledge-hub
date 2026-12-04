/-!
# Concept Bottleneck Model Factorized Weight-Count Identity (arXiv:2612.01077)
Original paper: Patrick Knab, David Steinmann, Christian Bartelt, Kristian Kersting, Bernt Schiele, Thomas Seidl,
*What's in the Bottle? A Survey and Roadmap of Concept Bottleneck Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CBM bottleneck identity proving total concept-encoder plus task-head parameters factor cleanly through concept bottleneck width `K` (`dIn * K + K * dOut = K * (dIn + dOut)`):
2. Zero-axiom `[]` `(512, 32, 10)` CBM kernel.
-/

theorem cbm_param_factor (dIn K dOut : Nat) :
    dIn * K + K * dOut = K * (dIn + dOut) := by
  rw [Nat.mul_comm dIn K, ← Nat.mul_add]

theorem cbm_kernel : 512 * 32 + 32 * 10 = 16704 ∧ 32 * (512 + 10) = 16704 := by
  exact ⟨rfl, rfl⟩

#print axioms cbm_param_factor
#print axioms cbm_kernel
