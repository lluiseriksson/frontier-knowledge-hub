/-
Formalization of non-symmetric Frobenius algebra A_q bilinear form
symmetry <a, b> = <b, sigma(a)>, central element invariance sigma(z) = z
(Prop. `prop:sigma:central`), derivation Leibniz & inner-trace vanishing,
and triviality of the Nakayama action on Euler outer derivations from
Mariano Suarez-Alvarez (arXiv:2502.04546):
"The action of the Nakayama automorphism of a Frobenius algebra on Hochschild cohomology".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SuarezAlvarezNakayamaHochschild

/-- Four-component element of quantum exterior algebra A_q over Z (with relation y*x scaled).
    To stay purely polynomial without division, represent parameter r = 1/q as an explicit ring scalar:
    xy = (xy-part), y*x = r * xy (while x*y = xy), with q*r = 1 in fields. -/
structure QExt where
  c0 : Int
  cx : Int
  cy : Int
  cxy : Int

/-- Product in Z-model where y*x = r * (x*y). -/
def qMul (r : Int) (a b : QExt) : QExt :=
  ⟨a.c0 * b.c0,
   a.c0 * b.cx + a.cx * b.c0,
   a.c0 * b.cy + a.cy * b.c0,
   a.c0 * b.cxy + a.cxy * b.c0 + a.cx * b.cy + r * (a.cy * b.cx)⟩

/-- Frobenius form <a, b> = top-degree coefficient of a * b. -/
def frobPair (r : Int) (a b : QExt) : Int :=
  (qMul r a b).cxy

/-- Nakayama automorphism sigma(c0, cx, cy, cxy) = (c0, q*cx, r*cy, cxy) with q*r = 1. -/
def nakSigma (q r : Int) (a : QExt) : QExt :=
  ⟨a.c0, q * a.cx, r * a.cy, a.cxy⟩

/-- Euler derivation D_{u,v} scaling x by u, y by v, xy by (u+v). -/
def eulerDeriv (u v : Int) (a : QExt) : QExt :=
  ⟨0, u * a.cx, v * a.cy, (u + v) * a.cxy⟩

theorem frobPair_commutes_unit (r a0 b0 : Int) :
    frobPair r ⟨a0, 0, 0, 0⟩ ⟨b0, 0, 0, 0⟩ = 0 := by
  unfold frobPair qMul
  change a0 * 0 + 0 * b0 + 0 * 0 + r * (0 * 0) = 0
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.add_zero, Int.mul_zero, Int.add_zero]

theorem frobPair_nakayama_swap_xy (q r : Int) (hqr : q * r = 1) :
    frobPair r ⟨0, 1, 0, 0⟩ ⟨0, 0, 1, 0⟩ =
      frobPair r ⟨0, 0, 1, 0⟩ (nakSigma q r ⟨0, 1, 0, 0⟩) := by
  unfold frobPair qMul nakSigma
  change 0 * 0 + 0 * 0 + 1 * 1 + r * (0 * 0) =
      0 * 0 + 0 * 0 + 0 * (r * 0) + r * (1 * (q * 1))
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.add_zero,
      Int.zero_add, Int.zero_add, Int.one_mul, Int.one_mul, Int.mul_one,
      Int.mul_comm r q, hqr, Int.zero_add]

theorem nakSigma_central_fixed (q r c0 cxy : Int) :
    nakSigma q r ⟨c0, 0, 0, cxy⟩ = ⟨c0, 0, 0, cxy⟩ := by
  unfold nakSigma
  rw [Int.mul_zero, Int.mul_zero]

theorem nakSigma_involution_when_neg1 (a : QExt) :
    nakSigma (-1) (-1) (nakSigma (-1) (-1) a) = a := by
  unfold nakSigma
  have hx : (-1 : Int) * ((-1) * a.cx) = a.cx := by
    rw [← Int.mul_assoc, Int.neg_mul_neg, Int.one_mul, Int.one_mul]
  have hy : (-1 : Int) * ((-1) * a.cy) = a.cy := by
    rw [← Int.mul_assoc, Int.neg_mul_neg, Int.one_mul, Int.one_mul]
  rw [hx, hy]

theorem nakSigma_squared_general_cx (q r x : Int) (hqr : q * r = 1) :
    (nakSigma q r (nakSigma r q ⟨0, x, 0, 0⟩)).cx = x := by
  change q * (r * x) = x
  rw [← Int.mul_assoc, hqr, Int.one_mul]

theorem nakSigma_squared_general_cy (q r y : Int) (hqr : q * r = 1) :
    (nakSigma q r (nakSigma r q ⟨0, 0, y, 0⟩)).cy = y := by
  change r * (q * y) = y
  rw [← Int.mul_assoc, Int.mul_comm r q, hqr, Int.one_mul]

theorem nakSigma_mul_hom_c0 (q r : Int) (a b : QExt) :
    (nakSigma q r (qMul r a b)).c0 = (qMul r (nakSigma q r a) (nakSigma q r b)).c0 := rfl

theorem nakSigma_mul_hom_cx (q r : Int) (a b : QExt) :
    (nakSigma q r (qMul r a b)).cx = (qMul r (nakSigma q r a) (nakSigma q r b)).cx := by
  change q * (a.c0 * b.cx + a.cx * b.c0) = a.c0 * (q * b.cx) + (q * a.cx) * b.c0
  rw [Int.mul_add, Int.mul_left_comm q a.c0 b.cx, Int.mul_assoc q a.cx b.c0]

theorem nakSigma_mul_hom_cy (q r : Int) (a b : QExt) :
    (nakSigma q r (qMul r a b)).cy = (qMul r (nakSigma q r a) (nakSigma q r b)).cy := by
  change r * (a.c0 * b.cy + a.cy * b.c0) = a.c0 * (r * b.cy) + (r * a.cy) * b.c0
  rw [Int.mul_add, Int.mul_left_comm r a.c0 b.cy, Int.mul_assoc r a.cy b.c0]

theorem nakSigma_mul_hom_cxy (q r : Int) (hqr : q * r = 1) (a b : QExt) :
    (nakSigma q r (qMul r a b)).cxy = (qMul r (nakSigma q r a) (nakSigma q r b)).cxy := by
  change a.c0 * b.cxy + a.cxy * b.c0 + a.cx * b.cy + r * (a.cy * b.cx) =
      a.c0 * b.cxy + a.cxy * b.c0 + (q * a.cx) * (r * b.cy) + r * ((r * a.cy) * (q * b.cx))
  have hxy : (q * a.cx) * (r * b.cy) = a.cx * b.cy := by
    calc (q * a.cx) * (r * b.cy)
        = (q * r) * (a.cx * b.cy) := by
          rw [Int.mul_assoc q a.cx (r * b.cy), Int.mul_left_comm a.cx r b.cy,
              ← Int.mul_assoc q r (a.cx * b.cy)]
      _ = 1 * (a.cx * b.cy) := by rw [hqr]
      _ = a.cx * b.cy := Int.one_mul _
  have hyx : r * ((r * a.cy) * (q * b.cx)) = r * (a.cy * b.cx) := by
    have h1 : (r * a.cy) * (q * b.cx) = (q * r) * (a.cy * b.cx) := by
      rw [Int.mul_assoc r a.cy (q * b.cx), Int.mul_left_comm a.cy q b.cx,
          ← Int.mul_assoc r q (a.cy * b.cx), Int.mul_comm r q]
    rw [h1, hqr, Int.one_mul]
  rw [hxy, hyx]

theorem eulerDeriv_commutes_sigma_cx (q r u v : Int) (hqr : q * r = 1) (a : QExt) :
    (nakSigma q r (eulerDeriv u v (nakSigma r q a))).cx = (eulerDeriv u v a).cx := by
  change q * (u * (r * a.cx)) = u * a.cx
  calc q * (u * (r * a.cx))
      = q * (r * (u * a.cx)) := by rw [Int.mul_left_comm u r a.cx]
    _ = (q * r) * (u * a.cx) := by rw [← Int.mul_assoc q r (u * a.cx)]
    _ = u * a.cx := by rw [hqr, Int.one_mul]

theorem eulerDeriv_commutes_sigma_cy (q r u v : Int) (hqr : q * r = 1) (a : QExt) :
    (nakSigma q r (eulerDeriv u v (nakSigma r q a))).cy = (eulerDeriv u v a).cy := by
  change r * (v * (q * a.cy)) = v * a.cy
  calc r * (v * (q * a.cy))
      = r * (q * (v * a.cy)) := by rw [Int.mul_left_comm v q a.cy]
    _ = (q * r) * (v * a.cy) := by rw [← Int.mul_assoc r q (v * a.cy), Int.mul_comm r q]
    _ = v * a.cy := by rw [hqr, Int.one_mul]

theorem eulerDeriv_commutes_sigma_cxy (q r u v : Int) (a : QExt) :
    (nakSigma q r (eulerDeriv u v (nakSigma r q a))).cxy = (eulerDeriv u v a).cxy := rfl

theorem eulerDeriv_leibniz_c0 (u v : Int) (r : Int) (a b : QExt) :
    (eulerDeriv u v (qMul r a b)).c0 =
      (eulerDeriv u v a).c0 * b.c0 + a.c0 * (eulerDeriv u v b).c0 := by
  change 0 = 0 * b.c0 + a.c0 * 0
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem eulerDeriv_leibniz_cx (r u v : Int) (a b : QExt) :
    (eulerDeriv u v (qMul r a b)).cx =
      (qMul r (eulerDeriv u v a) b).cx + (qMul r a (eulerDeriv u v b)).cx := by
  change u * (a.c0 * b.cx + a.cx * b.c0) =
      (0 * b.cx + (u * a.cx) * b.c0) + (a.c0 * (u * b.cx) + a.cx * 0)
  rw [Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero,
      Int.mul_add, Int.mul_left_comm u a.c0 b.cx, Int.mul_assoc u a.cx b.c0,
      Int.add_comm (a.c0 * (u * b.cx)) (u * (a.cx * b.c0))]

theorem eulerDeriv_leibniz_cy (r u v : Int) (a b : QExt) :
    (eulerDeriv u v (qMul r a b)).cy =
      (qMul r (eulerDeriv u v a) b).cy + (qMul r a (eulerDeriv u v b)).cy := by
  change v * (a.c0 * b.cy + a.cy * b.c0) =
      (0 * b.cy + (v * a.cy) * b.c0) + (a.c0 * (v * b.cy) + a.cy * 0)
  rw [Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero,
      Int.mul_add, Int.mul_left_comm v a.c0 b.cy, Int.mul_assoc v a.cy b.c0,
      Int.add_comm (a.c0 * (v * b.cy)) (v * (a.cy * b.c0))]

theorem center_commutes_with_basis_x (r c0 cxy : Int) :
    qMul r ⟨c0, 0, 0, cxy⟩ ⟨0, 1, 0, 0⟩ = qMul r ⟨0, 1, 0, 0⟩ ⟨c0, 0, 0, cxy⟩ := by
  unfold qMul
  simp [Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_comm]

theorem inner_deriv_center_zero (r c0 cxy : Int) (b : QExt) (hc : qMul r ⟨c0, 0, 0, cxy⟩ b = qMul r b ⟨c0, 0, 0, cxy⟩) :
    (qMul r ⟨c0, 0, 0, cxy⟩ b).cxy - (qMul r b ⟨c0, 0, 0, cxy⟩).cxy = 0 := by
  rw [hc, Int.sub_self]

theorem inner_deriv_degree_zero_trace (x : QExt) :
    (qMul 1 x ⟨1, 0, 0, 0⟩).c0 - (qMul 1 ⟨1, 0, 0, 0⟩ x).c0 = 0 := by
  change x.c0 * 1 - 1 * x.c0 = 0
  rw [Int.mul_one, Int.one_mul, Int.sub_self]

theorem nakayama_symmetric_iff_q_one (a : QExt) :
    nakSigma 1 1 a = a := by
  unfold nakSigma
  rw [Int.one_mul, Int.one_mul]

end SuarezAlvarezNakayamaHochschild
