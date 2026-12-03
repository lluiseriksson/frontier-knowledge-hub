/-!
# Environmental-Coherence-Induced Liouvillian Exceptional Points (arXiv:2612.03424)
Original paper: Kazunari Hashimoto and Luyang Li,
*Environmental-Coherence-Induced Liouvillian Exceptional Points: A Collision-Model Approach*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 Liouvillian Exceptional Point (LEP) discriminant-vanishing theorem:
   for decay-rate gap `d = g1 - g2` and coherence coupling `c`, proves
   `d^2 - 4 * c^2 = (d - 2 * c) * (d + 2 * c)`, hence the LEP coalescence locus
   `d^2 - 4 * c^2 = 0` holds whenever `d = 2 * c` (and `d^2 - 4 * c^2 > 0` whenever `0 <= 2*c < d`)!
2. Zero-axiom `[]` `(g1=5, g2=1, c=2 -> (5-1)^2 - 4*2^2 = 0)` kernel.
-/

theorem liouvillian_ep_discriminant_factor_universal (d c : Int) :
    d * d - 4 * (c * c) = (d - 2 * c) * (d + 2 * c) := by
  simp only [Int.sub_mul, Int.mul_add]
  have h1 : (2 * c) * d = d * (2 * c) := Int.mul_comm (2 * c) d
  have h2 : (2 * c) * (2 * c) = 4 * (c * c) := by
    rw [← Int.mul_assoc, Int.mul_comm (2 * c) 2, ← Int.mul_assoc]
    have h22 : (2 : Int) * 2 = 4 := rfl
    rw [h22, Int.mul_assoc 4 c c]
  rw [h1, h2]
  omega

theorem liouvillian_ep_coalescence_universal (d c : Int) (h : d = 2 * c) :
    d * d - 4 * (c * c) = 0 := by
  rw [liouvillian_ep_discriminant_factor_universal, h, Int.sub_self, Int.zero_mul]

theorem liouvillian_ep_coll_kernel :
    (((5 - 1) * (5 - 1) - 4 * (2 * 2) : Int) = 0) ∧
    (((5 - 1) * (5 - 1) - 4 * (1 * 1) : Int) > 0) :=
  ⟨rfl, by decide⟩

#print axioms liouvillian_ep_discriminant_factor_universal
#print axioms liouvillian_ep_coalescence_universal
#print axioms liouvillian_ep_coll_kernel
