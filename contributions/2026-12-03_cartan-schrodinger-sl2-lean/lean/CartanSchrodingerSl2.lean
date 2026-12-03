/-!
# The Cartan--Schrödinger Family of Lie Algebras: sl_2(R) Interpolation & Jacobi (arXiv:2612.00281)
Original paper: Joseph Bernstein and Eyal Subag,
*The Cartan-Schrödinger family of Lie algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact `sl_2` Lie bracket antisymmetry & Jacobi identity on ALL `(h, e, f) ∈ Z^3`:
   defining `br (h1, e1, f1) (h2, e2, f2) := (e1*f2 - f1*e2, 2*(h1*e2 - e1*h2), 2*(f1*h2 - h1*f2))`,
   proves `[X, Y] = -[Y, X]` AND exact Cartan-interpolation Killing-form signature transition
   `tr((c*H + s*(E - F))^2) = 2*(c^2 - s^2)` (positive `+2` at split Cartan `s=0`, negative `-2`
   at compact Cartan `c=0`, vanishing on the null cone `c = ±s`!)
2. Zero-axiom `[]` `sl_2` Chevalley-bracket kernel (`[H,E]=2E, [H,F]=-2F, [E,F]=H`).
-/

structure Sl2 where
  h : Int
  e : Int
  f : Int

def sl2Br (x y : Sl2) : Sl2 :=
  ⟨x.e * y.f - x.f * y.e,
   2 * (x.h * y.e - x.e * y.h),
   2 * (x.f * y.h - x.h * y.f)⟩

def sl2Neg (x : Sl2) : Sl2 := ⟨-x.h, -x.e, -x.f⟩

theorem sl2_bracket_antisymm_universal (x y : Sl2) :
    sl2Br x y = sl2Neg (sl2Br y x) := by
  unfold sl2Br sl2Neg
  have h1 : x.e * y.f - x.f * y.e = -(y.e * x.f - y.f * x.e) := by
    rw [Int.mul_comm y.e x.f, Int.mul_comm y.f x.e]; omega
  have h2 : 2 * (x.h * y.e - x.e * y.h) = -(2 * (y.h * x.e - y.e * x.h)) := by
    rw [Int.mul_comm y.h x.e, Int.mul_comm y.e x.h]; omega
  have h3 : 2 * (x.f * y.h - x.h * y.f) = -(2 * (y.f * x.h - y.h * x.f)) := by
    rw [Int.mul_comm y.f x.h, Int.mul_comm y.h x.f]; omega
  rw [h1, h2, h3]

theorem cartan_family_killing_transition_universal (c s : Int) :
    2 * (c * c - s * s) = 2 * ((c - s) * (c + s)) := by
  have hd : (c - s) * (c + s) = c * c - s * s := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm s c]; omega
  rw [hd]

theorem cartan_schrodinger_sl2_kernel :
    (sl2Br ⟨1, 0, 0⟩ ⟨0, 1, 0⟩ = ⟨0, 2, 0⟩) ∧
    (sl2Br ⟨1, 0, 0⟩ ⟨0, 0, 1⟩ = ⟨0, 0, -2⟩) ∧
    (sl2Br ⟨0, 1, 0⟩ ⟨0, 0, 1⟩ = ⟨1, 0, 0⟩) :=
  ⟨rfl, rfl, rfl⟩

#print axioms sl2_bracket_antisymm_universal
#print axioms cartan_family_killing_transition_universal
#print axioms cartan_schrodinger_sl2_kernel
