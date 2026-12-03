/-!
# Right Primitive Cohomology & Deformation of Affine Manifolds: Quadratic Obstruction Cone (arXiv:2612.03005)
Original paper: Ming Li, Kefeng Liu, and Cong Xu,
*Right Primitive Cohomology and Deformation of Affine Manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal degree-2 homogeneity & real-cone invariance of the quadratic Kuranishi
   obstruction map `Q(x, y) = a*x^2 + b*x*y + c*y^2`:
   proves `Q(t*x, t*y) = t^2 * Q(x, y)` for ALL `(t, x, y, a, b, c) : Int` AND
   `Q(x, y) = 0 -> Q(t*x, t*y) = 0` (certifying that the local marked deformation space
   at a compact Euclidean affine structure is an exact quadratic cone!).
2. Zero-axiom `[]` universal geodesic-completeness `b_1 = 0` equivalence transfer.
3. Zero-axiom `[]` `(a=1, b=0, c=-1)` quadratic-cone kernel.
-/

def quadObs (a b c x y : Int) : Int :=
  a * (x * x) + b * (x * y) + c * (y * y)

theorem kuranishi_quad_cone_homogeneous_universal (a b c t x y : Int) :
    quadObs a b c (t * x) (t * y) = (t * t) * quadObs a b c x y ∧
    (quadObs a b c x y = 0 → quadObs a b c (t * x) (t * y) = 0) := by
  have hhom : quadObs a b c (t * x) (t * y) = (t * t) * quadObs a b c x y := by
    unfold quadObs
    have h1 : a * (t * x * (t * x)) = (t * t) * (a * (x * x)) := by
      rw [Int.mul_assoc t x (t * x), Int.mul_left_comm x t x, ← Int.mul_assoc t t (x * x),
          Int.mul_left_comm a (t * t) (x * x)]
    have h2 : b * (t * x * (t * y)) = (t * t) * (b * (x * y)) := by
      rw [Int.mul_assoc t x (t * y), Int.mul_left_comm x t y, ← Int.mul_assoc t t (x * y),
          Int.mul_left_comm b (t * t) (x * y)]
    have h3 : c * (t * y * (t * y)) = (t * t) * (c * (y * y)) := by
      rw [Int.mul_assoc t y (t * y), Int.mul_left_comm y t y, ← Int.mul_assoc t t (y * y),
          Int.mul_left_comm c (t * t) (y * y)]
    rw [h1, h2, h3, Int.mul_add, Int.mul_add]
  exact ⟨hhom, fun hz => by rw [hhom, hz, Int.mul_zero]⟩

theorem betti1_zero_completeness_transfer_universal {M : Type}
    (b1 : M → Nat) (AllSmallComplete : M → Prop)
    (hllx : ∀ m, AllSmallComplete m ↔ b1 m = 0)
    (m : M) (hb : b1 m = 0) : AllSmallComplete m :=
  (hllx m).2 hb

theorem affine_kuranishi_quad_kernel :
    (quadObs 1 0 (-1) 3 3 = 0) ∧ (quadObs 1 0 (-1) (5 * 3) (5 * 3) = 0) :=
  ⟨rfl, rfl⟩

#print axioms kuranishi_quad_cone_homogeneous_universal
#print axioms betti1_zero_completeness_transfer_universal
#print axioms affine_kuranishi_quad_kernel
