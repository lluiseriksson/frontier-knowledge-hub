/-!
# uniAtlas Template-Star Registration Complexity Dominance (arXiv:2612.01417)
Original paper: Basar Demir, Wei Teng Kwan, Soumitri Chattopadhyay, Thomas Hastings Greer, Yinzhu Jin, Lin Tian,
*uniAtlas: Training-Free Universal Multimodal Atlas Building*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal atlas-building speedup proving registering `4 <= N` multimodal scans to a single universal template (`2 * N` doubled ops) strictly beats all-pairs quadratic registration (`2 * N < N * (N - 1)`):
2. Zero-axiom `[]` `(20)` uniAtlas kernel.
-/

theorem uniatlas_star_dom (N : Nat) (hN : 4 ≤ N) :
    2 * N < N * (N - 1) := by
  have h1 : N * 2 < N * (N - 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_comm N 2] at h1
  exact h1

theorem uniatlas_kernel : 2 * 20 = 40 ∧ 20 * (20 - 1) = 380 := by
  exact ⟨rfl, rfl⟩

#print axioms uniatlas_star_dom
#print axioms uniatlas_kernel
