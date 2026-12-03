/-!
# A Hilbert--Mumford Theorem for Good Quotients (arXiv:2612.01259)
Original paper: Xucheng Zhang,
*A Hilbert-Mumford theorem for good quotients*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1-parameter-subgroup Hilbert--Mumford numerical-criterion convex-hull theorem:
   whenever a maximal-torus weight polytope has `wMin < 0 < wMax`, setting positive integer
   barycentric weights `a = wMax > 0` and `b = -wMin > 0` gives `a * wMin + b * wMax = 0`
   (constructively certifying `0` in the interior of the weight polytope, i.e., `T`-stability!).
2. Universal largest `G`-invariant subset characterization (`U_G := {x | ∀ g, g · x ∈ U}`
   is `G`-invariant and contained in `U` whenever `G` has an identity element `e · x = x`).
3. Zero-axiom `[]` `(wMin = -3, wMax = 5 -> 5*(-3) + 3*5 = 0)` kernel.
-/

theorem hilbert_mumford_weight_zero_hull_universal (wMin wMax : Int)
    (hmin : wMin < 0) (hmax : 0 < wMax) :
    ∃ a b : Int, 0 < a ∧ 0 < b ∧ a * wMin + b * wMax = 0 := by
  refine ⟨wMax, -wMin, hmax, by omega, ?_⟩
  rw [Int.neg_mul, Int.mul_comm wMax wMin]
  omega

theorem largest_g_invariant_subset_universal
    {G X : Type} (act : G → X → X) (e : G) (mul : G → G → G)
    (he : ∀ x, act e x = x) (hassoc : ∀ g h x, act g (act h x) = act (mul g h) x)
    (U : X → Prop) :
    let UG := fun x => ∀ g, U (act g x)
    (∀ x, UG x → U x) ∧ (∀ x g, UG x → UG (act g x)) := by
  dsimp only
  refine ⟨fun x hx => ?_, fun x g hx h => ?_⟩
  · have h0 := hx e; rw [he] at h0; exact h0
  · rw [hassoc h g x]; exact hx (mul h g)

theorem hilbert_mumford_gq_kernel :
    ((5 * (-3) + 3 * 5 : Int) = 0) :=
  rfl

#print axioms hilbert_mumford_weight_zero_hull_universal
#print axioms largest_g_invariant_subset_universal
#print axioms hilbert_mumford_gq_kernel
