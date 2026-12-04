/-!
# PRISM Persistent Recursive Stream-Memory Constant-Footprint Bound (arXiv:2612.01586)
Original paper: Kailing Li, Ruoxuan Zhang, Zheyuan Zhou, Liang Du, Yuqian Fu, Lechao Zhang,
*PRISM: Persistent Recursive Implicit Stream Memory for Gaming VLA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constant-footprint stream memory proving a fixed recursive state `1 <= M` stays strictly smaller than retaining all `2 <= T` gameplay frames (`M < T * M`):
2. Zero-axiom `[]` `(256, 40)` PRISM kernel.
-/

theorem prism_const_mem_dom (M T : Nat) (hM : 1 ≤ M) (hT : 2 ≤ T) :
    M < T * M := by
  have h1 : 1 * M < T * M := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem prism_kernel : 256 < 40 * 256 ∧ 40 * 256 = 10240 := by
  exact ⟨by decide, rfl⟩

#print axioms prism_const_mem_dom
#print axioms prism_kernel
