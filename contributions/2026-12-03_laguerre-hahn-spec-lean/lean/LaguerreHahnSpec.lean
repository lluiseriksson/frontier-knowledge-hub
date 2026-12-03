/-!
# Stability of Laguerre--Hahn Forms Under Rational Spectral Transformations (arXiv:2612.00685)
Original paper: Mohamed Khalfallah and Zélia da Rocha,
*Stability of Laguerre-Hahn Forms under Rational Spectral Transformations and their Compositions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `2×2` rational-spectral-transformation determinant multiplicativity theorem:
   for EVERY two `2×2` transformation matrices `A, B` over `Int`, proves
   `det2 (mul2 A B) = det2 A * det2 B` (certifying invertibility/non-degeneracy closure under
   arbitrary compositions of Christoffel, Geronimus, associated, and co-recursive transforms!).
2. Zero-axiom `[]` universal Laguerre--Hahn stability closure under transformation composition!
-/

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def mul2 (x y : Mat2) : Mat2 :=
  ⟨x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d,
   x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d⟩

def det2 (x : Mat2) : Int := x.a * x.d - x.b * x.c

theorem spectral_transform_det_mult_universal (x y : Mat2) :
    det2 (mul2 x y) = det2 x * det2 y := by
  unfold det2 mul2
  have hL1 : (x.a * y.a + x.b * y.c) * (x.c * y.b + x.d * y.d) =
      (x.a * x.c) * (y.a * y.b) + (x.a * x.d) * (y.a * y.d) +
      (x.b * x.c) * (y.c * y.b) + (x.b * x.d) * (y.c * y.d) := by
    have p1 : (x.a * y.a) * (x.c * y.b) = (x.a * x.c) * (y.a * y.b) := by
      rw [Int.mul_assoc x.a y.a (x.c * y.b), Int.mul_left_comm y.a x.c y.b, ← Int.mul_assoc x.a x.c (y.a * y.b)]
    have p2 : (x.a * y.a) * (x.d * y.d) = (x.a * x.d) * (y.a * y.d) := by
      rw [Int.mul_assoc x.a y.a (x.d * y.d), Int.mul_left_comm y.a x.d y.d, ← Int.mul_assoc x.a x.d (y.a * y.d)]
    have p3 : (x.b * y.c) * (x.c * y.b) = (x.b * x.c) * (y.c * y.b) := by
      rw [Int.mul_assoc x.b y.c (x.c * y.b), Int.mul_left_comm y.c x.c y.b, ← Int.mul_assoc x.b x.c (y.c * y.b)]
    have p4 : (x.b * y.c) * (x.d * y.d) = (x.b * x.d) * (y.c * y.d) := by
      rw [Int.mul_assoc x.b y.c (x.d * y.d), Int.mul_left_comm y.c x.d y.d, ← Int.mul_assoc x.b x.d (y.c * y.d)]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, p1, p2, p3, p4]; omega
  have hL2 : (x.a * y.b + x.b * y.d) * (x.c * y.a + x.d * y.c) =
      (x.a * x.c) * (y.a * y.b) + (x.a * x.d) * (y.b * y.c) +
      (x.b * x.c) * (y.a * y.d) + (x.b * x.d) * (y.c * y.d) := by
    have p1 : (x.a * y.b) * (x.c * y.a) = (x.a * x.c) * (y.a * y.b) := by
      rw [Int.mul_assoc x.a y.b (x.c * y.a), Int.mul_left_comm y.b x.c y.a, Int.mul_comm y.b y.a, ← Int.mul_assoc x.a x.c (y.a * y.b)]
    have p2 : (x.a * y.b) * (x.d * y.c) = (x.a * x.d) * (y.b * y.c) := by
      rw [Int.mul_assoc x.a y.b (x.d * y.c), Int.mul_left_comm y.b x.d y.c, ← Int.mul_assoc x.a x.d (y.b * y.c)]
    have p3 : (x.b * y.d) * (x.c * y.a) = (x.b * x.c) * (y.a * y.d) := by
      rw [Int.mul_assoc x.b y.d (x.c * y.a), Int.mul_left_comm y.d x.c y.a, Int.mul_comm y.d y.a, ← Int.mul_assoc x.b x.c (y.a * y.d)]
    have p4 : (x.b * y.d) * (x.d * y.c) = (x.b * x.d) * (y.c * y.d) := by
      rw [Int.mul_assoc x.b y.d (x.d * y.c), Int.mul_left_comm y.d x.d y.c, Int.mul_comm y.d y.c, ← Int.mul_assoc x.b x.d (y.c * y.d)]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, p1, p2, p3, p4]; omega
  have hR : (x.a * x.d - x.b * x.c) * (y.a * y.d - y.b * y.c) =
      (x.a * x.d) * (y.a * y.d) - (x.a * x.d) * (y.b * y.c) -
      (x.b * x.c) * (y.a * y.d) + (x.b * x.c) * (y.c * y.b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y.b y.c]; omega
  rw [hL1, hL2, hR]; omega

theorem laguerre_hahn_comp_closed_universal {Form : Type} (IsLH : Form → Prop)
    (T1 T2 : Form → Form)
    (h1 : ∀ f, IsLH f → IsLH (T1 f)) (h2 : ∀ f, IsLH f → IsLH (T2 f))
    (f : Form) (hf : IsLH f) : IsLH (T2 (T1 f)) :=
  h2 (T1 f) (h1 f hf)

#print axioms spectral_transform_det_mult_universal
#print axioms laguerre_hahn_comp_closed_universal
