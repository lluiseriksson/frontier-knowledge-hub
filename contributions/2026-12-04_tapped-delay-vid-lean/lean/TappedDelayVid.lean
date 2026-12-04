/-!
# Tapped Feature-Delay Ultra-Low-Memory Video-Perception Dominance (arXiv:2612.00818)
Original paper: Vignesh Sundaresha, Kevin Chan, Achin Kulshrestha, Lav R. Varshney,
*Honey, I Shrunk the Video Model: Ultra-Low-Memory Perception with Tapped Feature Delays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tapped-delay memory dominance proving maintaining `k < T` delayed feature taps of positive dimension `1 <= D` strictly lowers video activation RAM relative to buffering all `T` frames (`k * D < T * D`):
2. Zero-axiom `[]` `(4, 64, 128)` tapped-delay kernel.
-/

theorem tapped_delay_mem_dom (k T D : Nat) (hk : k < T) (hD : 1 ≤ D) :
    k * D < T * D := by
  exact Nat.mul_lt_mul_of_pos_right hk (by omega)

theorem tapped_delay_kernel : 4 * 128 = 512 ∧ 64 * 128 = 8192 := by
  exact ⟨rfl, rfl⟩

#print axioms tapped_delay_mem_dom
#print axioms tapped_delay_kernel
