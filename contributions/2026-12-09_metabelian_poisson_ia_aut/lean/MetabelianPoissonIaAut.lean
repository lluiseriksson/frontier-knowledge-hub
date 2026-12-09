/-
  arXiv:2612.10775 — Free Metabelian Poisson Algebras & IA Automorphism Group Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MetabelianPoissonIaAut

structure MetaElem where
  lin : Int
  brk : Int

def metaAdd (x y : MetaElem) : MetaElem := ⟨x.lin + y.lin, x.brk + y.brk⟩
def metaMul (x y : MetaElem) : MetaElem := ⟨x.lin * y.lin, x.lin * y.brk + x.brk * y.lin⟩
def iaShift (a : Int) (x : MetaElem) : MetaElem := ⟨x.lin, x.brk + a * x.lin⟩
def poisson2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

theorem meta_add_comm (x y : MetaElem) : metaAdd x y = metaAdd y x := by
  unfold metaAdd
  rw [Int.add_comm x.lin y.lin, Int.add_comm x.brk y.brk]

theorem meta_add_assoc (x y z : MetaElem) :
    metaAdd (metaAdd x y) z = metaAdd x (metaAdd y z) := by
  unfold metaAdd
  rw [Int.add_assoc x.lin y.lin z.lin, Int.add_assoc x.brk y.brk z.brk]

theorem meta_mul_comm (x y : MetaElem) : metaMul x y = metaMul y x := by
  unfold metaMul
  rw [Int.mul_comm x.lin y.lin, Int.add_comm (x.lin * y.brk) (x.brk * y.lin)]
  rw [Int.mul_comm x.brk y.lin, Int.mul_comm x.lin y.brk]

theorem meta_mul_assoc (x y z : MetaElem) :
    metaMul (metaMul x y) z = metaMul x (metaMul y z) := by
  unfold metaMul
  have hl : (x.lin * y.lin) * z.lin = x.lin * (y.lin * z.lin) :=
    Int.mul_assoc x.lin y.lin z.lin
  have hb :
      x.lin * y.lin * z.brk + (x.lin * y.brk + x.brk * y.lin) * z.lin =
      x.lin * (y.lin * z.brk + y.brk * z.lin) + x.brk * (y.lin * z.lin) := by
    rw [Int.add_mul, Int.mul_add]
    rw [Int.mul_assoc x.lin y.lin z.brk, Int.mul_assoc x.lin y.brk z.lin, Int.mul_assoc x.brk y.lin z.lin]
    rw [Int.add_assoc (x.lin * (y.lin * z.brk)) (x.lin * (y.brk * z.lin)) (x.brk * (y.lin * z.lin))]
  rw [hl, hb]

theorem meta_derived_product_zero (b1 b2 : Int) :
    metaMul ⟨0, b1⟩ ⟨0, b2⟩ = ⟨0, 0⟩ := by
  unfold metaMul
  rw [Int.zero_mul, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem meta_mul_zero_left (y : MetaElem) :
    metaMul ⟨0, 0⟩ y = ⟨0, 0⟩ := by
  unfold metaMul
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem meta_mul_one_left (y : MetaElem) :
    metaMul ⟨1, 0⟩ y = y := by
  unfold metaMul
  rw [Int.one_mul, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem meta_mul_dist_add_left (x y z : MetaElem) :
    metaMul x (metaAdd y z) = metaAdd (metaMul x y) (metaMul x z) := by
  unfold metaMul metaAdd
  have hl : x.lin * (y.lin + z.lin) = x.lin * y.lin + x.lin * z.lin :=
    Int.mul_add x.lin y.lin z.lin
  have hb :
      x.lin * (y.brk + z.brk) + x.brk * (y.lin + z.lin) =
      (x.lin * y.brk + x.brk * y.lin) + (x.lin * z.brk + x.brk * z.lin) := by
    rw [Int.mul_add x.lin y.brk z.brk, Int.mul_add x.brk y.lin z.lin]
    rw [Int.add_assoc (x.lin * y.brk) (x.lin * z.brk) (x.brk * y.lin + x.brk * z.lin)]
    rw [Int.add_comm (x.lin * z.brk) (x.brk * y.lin + x.brk * z.lin)]
    rw [Int.add_assoc (x.brk * y.lin) (x.brk * z.lin) (x.lin * z.brk)]
    rw [← Int.add_assoc (x.lin * y.brk) (x.brk * y.lin) (x.brk * z.lin + x.lin * z.brk)]
    rw [Int.add_comm (x.brk * z.lin) (x.lin * z.brk)]
  rw [hl, hb]

theorem ia_shift_zero (x : MetaElem) : iaShift 0 x = x := by
  unfold iaShift
  rw [Int.zero_mul, Int.add_zero]

theorem ia_shift_comp (a b : Int) (x : MetaElem) :
    iaShift a (iaShift b x) = iaShift (a + b) x := by
  unfold iaShift
  rw [Int.add_mul, Int.add_comm (a * x.lin) (b * x.lin), Int.add_assoc x.brk (b * x.lin) (a * x.lin)]

theorem ia_shift_inv (a : Int) (x : MetaElem) :
    iaShift a (iaShift (-a) x) = x := by
  rw [ia_shift_comp, Int.add_right_neg, ia_shift_zero]

theorem ia_shift_comm (a b : Int) (x : MetaElem) :
    iaShift a (iaShift b x) = iaShift b (iaShift a x) := by
  rw [ia_shift_comp, ia_shift_comp, Int.add_comm a b]

theorem ia_shift_preserves_lin (a : Int) (x : MetaElem) :
    (iaShift a x).lin = x.lin := rfl

theorem ia_shift_mul_left (a : Int) (x y : MetaElem) :
    iaShift a (metaMul x y) = metaMul (iaShift a x) y := by
  unfold iaShift metaMul
  rw [Int.add_mul, Int.mul_assoc a x.lin y.lin, Int.add_assoc (x.lin * y.brk) (x.brk * y.lin)]

theorem ia_shift_mul_both (a b : Int) (x y : MetaElem) :
    iaShift (a + b) (metaMul x y) = metaMul (iaShift a x) (iaShift b y) := by
  unfold iaShift metaMul
  have h1 :
      x.lin * y.brk + x.brk * y.lin + (a + b) * (x.lin * y.lin) =
      x.lin * (y.brk + b * y.lin) + (x.brk + a * x.lin) * y.lin := by
    rw [Int.add_mul a b (x.lin * y.lin), Int.mul_add x.lin y.brk (b * y.lin), Int.add_mul x.brk (a * x.lin) y.lin]
    rw [← Int.mul_assoc a x.lin y.lin, ← Int.mul_assoc x.lin b y.lin, Int.mul_comm x.lin b]
    rw [← Int.mul_assoc b x.lin y.lin, Int.add_comm (a * x.lin * y.lin) (b * x.lin * y.lin)]
    rw [Int.add_assoc (x.lin * y.brk) (x.brk * y.lin) (b * x.lin * y.lin + a * x.lin * y.lin)]
    rw [Int.add_comm (x.brk * y.lin) (b * x.lin * y.lin + a * x.lin * y.lin)]
    rw [Int.add_assoc (b * x.lin * y.lin) (a * x.lin * y.lin) (x.brk * y.lin)]
    rw [← Int.add_assoc (x.lin * y.brk) (b * x.lin * y.lin) (a * x.lin * y.lin + x.brk * y.lin)]
    rw [Int.add_comm (a * x.lin * y.lin) (x.brk * y.lin)]
  rw [h1]

theorem ia_shift_add_hom (a : Int) (x y : MetaElem) :
    iaShift a (metaAdd x y) = metaAdd (iaShift a x) (iaShift a y) := by
  unfold iaShift metaAdd
  have h1 : x.brk + y.brk + a * (x.lin + y.lin) = (x.brk + a * x.lin) + (y.brk + a * y.lin) := by
    rw [Int.mul_add a x.lin y.lin, ← Int.add_assoc (x.brk + y.brk) (a * x.lin) (a * y.lin)]
    rw [Int.add_assoc x.brk y.brk (a * x.lin), Int.add_comm y.brk (a * x.lin)]
    rw [← Int.add_assoc x.brk (a * x.lin) y.brk, Int.add_assoc (x.brk + a * x.lin) y.brk (a * y.lin)]
  rw [h1]

theorem poisson2_diag (u1 u2 : Int) : poisson2 u1 u2 u1 u2 = 0 := by
  unfold poisson2
  rw [Int.mul_comm u2 u1, Int.sub_self]

theorem poisson2_skew (u1 u2 v1 v2 : Int) :
    poisson2 u1 u2 v1 v2 = -(poisson2 v1 v2 u1 u2) := by
  unfold poisson2
  rw [Int.neg_sub, Int.mul_comm v1 u2, Int.mul_comm v2 u1]

theorem poisson2_bilinear_left (u1 u2 w1 w2 v1 v2 : Int) :
    poisson2 (u1 + w1) (u2 + w2) v1 v2 =
      poisson2 u1 u2 v1 v2 + poisson2 w1 w2 v1 v2 := by
  unfold poisson2
  rw [Int.add_mul u1 w1 v2, Int.add_mul u2 w2 v1]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc (u1 * v2) (w1 * v2) (-(u2 * v1) + -(w2 * v1))]
  rw [Int.add_comm (w1 * v2) (-(u2 * v1) + -(w2 * v1))]
  rw [Int.add_assoc (-(u2 * v1)) (-(w2 * v1)) (w1 * v2)]
  rw [← Int.add_assoc (u1 * v2) (-(u2 * v1)) (-(w2 * v1) + w1 * v2)]
  rw [Int.add_comm (-(w2 * v1)) (w1 * v2)]

theorem poisson2_scale_left (c u1 u2 v1 v2 : Int) :
    poisson2 (c * u1) (c * u2) v1 v2 = c * poisson2 u1 u2 v1 v2 := by
  unfold poisson2
  rw [Int.mul_assoc c u1 v2, Int.mul_assoc c u2 v1, Int.mul_sub c (u1 * v2) (u2 * v1)]

end MetabelianPoissonIaAut
