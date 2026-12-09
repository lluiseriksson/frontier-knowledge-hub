/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11028
  Schulz, Capellino & Masciocchi — MIS Charm-Quark Shear-Bulk Tensor Orthogonality
  (20 theorems, Init-only).
-/

namespace MisCharmShearBulk

def tensorTr (m11 m22 m33 : Int) : Int := m11 + m22 + m33

def shearPart (m tr : Int) : Int := 3 * m - tr

def shearFrob9 (m11 m22 m33 m12 : Int) : Int :=
  shearPart m11 (tensorTr m11 m22 m33) * shearPart m11 (tensorTr m11 m22 m33) +
  shearPart m22 (tensorTr m11 m22 m33) * shearPart m22 (tensorTr m11 m22 m33) +
  shearPart m33 (tensorTr m11 m22 m33) * shearPart m33 (tensorTr m11 m22 m33) +
  2 * ((3 * m12) * (3 * m12))

def totFrob9 (m11 m22 m33 m12 : Int) : Int :=
  9 * (m11 * m11 + m22 * m22 + m33 * m33 + 2 * (m12 * m12))

theorem mis_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem shearPart_reconstruct (m tr : Int) : shearPart m tr + tr = 3 * m := by
  unfold shearPart
  exact Int.sub_add_cancel (3 * m) tr

theorem shearPart_sum_zero (m11 m22 m33 : Int) :
    shearPart m11 (tensorTr m11 m22 m33) +
    shearPart m22 (tensorTr m11 m22 m33) +
    shearPart m33 (tensorTr m11 m22 m33) = 0 := by
  unfold shearPart tensorTr
  have h1 : (3 * m11 - (m11 + m22 + m33)) + (3 * m22 - (m11 + m22 + m33)) + (3 * m33 - (m11 + m22 + m33)) =
      3 * (m11 + m22 + m33) - 3 * (m11 + m22 + m33) := by
    have ha : forall a b c t : Int, (a - t) + (b - t) + (c - t) = (a + b + c) - 3 * t := by
      intro a b c t
      rw [@Int.sub_eq_add_neg a t, @Int.sub_eq_add_neg b t, @Int.sub_eq_add_neg c t]
      rw [Int.add_assoc a (-t) (b + -t), Int.add_comm (-t) (b + -t), Int.add_assoc b (-t) (-t)]
      rw [<- Int.add_assoc a b (-t + -t), Int.add_assoc (a + b) (-t + -t) (c + -t)]
      rw [Int.add_comm (-t + -t) (c + -t), Int.add_assoc c (-t) (-t + -t)]
      rw [<- Int.add_assoc (a + b) c (-t + (-t + -t))]
      have h3 : 3 * t = t + (t + t) := by
        have h2 : (3 : Int) = 1 + 2 := rfl
        rw [h2, Int.add_mul 1 2 t, Int.one_mul t, Int.two_mul t]
      rw [h3, @Int.sub_eq_add_neg (a + b + c) (t + (t + t)), @Int.neg_add t (t + t), @Int.neg_add t t]
    rw [ha (3 * m11) (3 * m22) (3 * m33) (m11 + m22 + m33)]
    rw [<- Int.mul_add 3 m11 m22, <- Int.mul_add 3 (m11 + m22) m33]
  rw [h1, Int.sub_self]

theorem shearBulk_ortho (m11 m22 m33 : Int) :
    let tr := tensorTr m11 m22 m33
    shearPart m11 tr * tr + shearPart m22 tr * tr + shearPart m33 tr * tr = 0 := by
  intro tr
  rw [<- Int.add_mul (shearPart m11 tr) (shearPart m22 tr) tr]
  rw [<- Int.add_mul (shearPart m11 tr + shearPart m22 tr) (shearPart m33 tr) tr]
  rw [shearPart_sum_zero m11 m22 m33, Int.zero_mul]

theorem shearPart_pure_bulk (p : Int) :
    shearPart p (tensorTr p p p) = 0 := by
  unfold shearPart tensorTr
  have h3 : 3 * p = p + p + p := by
    have h2 : (3 : Int) = 1 + 2 := rfl
    rw [h2, Int.add_mul 1 2 p, Int.one_mul p, Int.two_mul p, <- Int.add_assoc p p p]
  rw [h3, Int.sub_self]

theorem shearFrob9_pure_bulk (p : Int) : shearFrob9 p p p 0 = 0 := by
  unfold shearFrob9
  rw [shearPart_pure_bulk p]
  rfl

theorem shearPart_zero_tr {m11 m22 m33 : Int} (htr : tensorTr m11 m22 m33 = 0) :
    shearPart m11 (tensorTr m11 m22 m33) = 3 * m11 := by
  rw [htr]
  unfold shearPart
  exact Int.sub_zero (3 * m11)

theorem shearFrob9_nonneg (m11 m22 m33 m12 : Int) : 0 <= shearFrob9 m11 m22 m33 m12 := by
  unfold shearFrob9
  exact Int.add_nonneg
    (Int.add_nonneg (Int.add_nonneg (mis_sq_nonneg _) (mis_sq_nonneg _)) (mis_sq_nonneg _))
    (Int.mul_nonneg (by decide) (mis_sq_nonneg _))

theorem totFrob9_nonneg (m11 m22 m33 m12 : Int) : 0 <= totFrob9 m11 m22 m33 m12 := by
  unfold totFrob9
  exact Int.mul_nonneg (by decide)
    (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (mis_sq_nonneg _) (mis_sq_nonneg _)) (mis_sq_nonneg _))
      (Int.mul_nonneg (by decide) (mis_sq_nonneg _)))

theorem shearPart_scale (k m tr : Int) : shearPart (k * m) (k * tr) = k * shearPart m tr := by
  unfold shearPart
  rw [<- Int.mul_assoc 3 k m, Int.mul_comm 3 k, Int.mul_assoc k 3 m, <- Int.mul_sub k (3 * m) tr]

theorem shearPart_add (m1 m2 t1 t2 : Int) :
    shearPart (m1 + m2) (t1 + t2) = shearPart m1 t1 + shearPart m2 t2 := by
  unfold shearPart
  rw [Int.mul_add 3 m1 m2]
  rw [@Int.sub_eq_add_neg (3 * m1 + 3 * m2) (t1 + t2), @Int.neg_add t1 t2]
  rw [@Int.sub_eq_add_neg (3 * m1) t1, @Int.sub_eq_add_neg (3 * m2) t2]
  rw [Int.add_assoc (3 * m1) (3 * m2) (-t1 + -t2), Int.add_comm (3 * m2) (-t1 + -t2)]
  rw [Int.add_assoc (-t1) (-t2) (3 * m2), Int.add_comm (-t2) (3 * m2)]
  rw [<- Int.add_assoc (3 * m1) (-t1) (3 * m2 + -t2)]

theorem tensorTr_perm (m11 m22 m33 : Int) : tensorTr m22 m11 m33 = tensorTr m11 m22 m33 := by
  unfold tensorTr
  rw [Int.add_comm m22 m11]

theorem tensorTr_scale (k m11 m22 m33 : Int) :
    tensorTr (k * m11) (k * m22) (k * m33) = k * tensorTr m11 m22 m33 := by
  unfold tensorTr
  rw [<- Int.mul_add k m11 m22, <- Int.mul_add k (m11 + m22) m33]

theorem shearPart_sq_expand (m tr : Int) :
    shearPart m tr * shearPart m tr = (9 * (m * m) + tr * tr) - 6 * (m * tr) := by
  unfold shearPart
  rw [Int.sub_mul (3 * m) tr (3 * m - tr), Int.mul_sub (3 * m) (3 * m) tr, Int.mul_sub tr (3 * m) tr]
  have h9 : (3 * m) * (3 * m) = 9 * (m * m) := by
    rw [Int.mul_assoc 3 m (3 * m), Int.mul_comm m (3 * m), Int.mul_assoc 3 m m, <- Int.mul_assoc 3 3 (m * m)]
    rfl
  have h3a : (3 * m) * tr = 3 * (m * tr) := Int.mul_assoc 3 m tr
  have h3b : tr * (3 * m) = 3 * (m * tr) := by
    rw [Int.mul_comm tr (3 * m), Int.mul_assoc 3 m tr]
  rw [h9, h3a, h3b]
  rw [@Int.sub_eq_add_neg (9 * (m * m)) (3 * (m * tr)), @Int.sub_eq_add_neg (3 * (m * tr)) (tr * tr)]
  rw [@Int.sub_eq_add_neg (9 * (m * m) + -(3 * (m * tr))) (3 * (m * tr) + -(tr * tr))]
  rw [@Int.neg_add (3 * (m * tr)) (-(tr * tr)), Int.neg_neg]
  rw [Int.add_assoc (9 * (m * m)) (-(3 * (m * tr))) (-(3 * (m * tr)) + tr * tr)]
  rw [<- Int.add_assoc (-(3 * (m * tr))) (-(3 * (m * tr))) (tr * tr)]
  rw [Int.add_comm (-(3 * (m * tr)) + -(3 * (m * tr))) (tr * tr)]
  rw [<- Int.add_assoc (9 * (m * m)) (tr * tr) (-(3 * (m * tr)) + -(3 * (m * tr)))]
  have h6 : 3 * (m * tr) + 3 * (m * tr) = 6 * (m * tr) := by
    rw [<- Int.two_mul (3 * (m * tr)), <- Int.mul_assoc 2 3 (m * tr)]
    rfl
  rw [<- @Int.neg_add (3 * (m * tr)) (3 * (m * tr)), h6]
  rw [<- @Int.sub_eq_add_neg (9 * (m * m) + tr * tr) (6 * (m * tr))]

theorem totFrob9_sub_bulk_diag (m11 m22 m33 : Int) :
    let tr := tensorTr m11 m22 m33
    shearPart m11 tr * shearPart m11 tr + shearPart m22 tr * shearPart m22 tr +
      shearPart m33 tr * shearPart m33 tr + 3 * (tr * tr) =
      9 * (m11 * m11 + m22 * m22 + m33 * m33) := by
  intro tr
  rw [shearPart_sq_expand m11 tr, shearPart_sq_expand m22 tr, shearPart_sq_expand m33 tr]
  have hsum : (9 * (m11 * m11) + tr * tr - 6 * (m11 * tr)) +
      (9 * (m22 * m22) + tr * tr - 6 * (m22 * tr)) +
      (9 * (m33 * m33) + tr * tr - 6 * (m33 * tr)) + 3 * (tr * tr) =
      9 * (m11 * m11 + m22 * m22 + m33 * m33) + (6 * (tr * tr) - 6 * ((m11 + m22 + m33) * tr)) := by
    rw [Int.mul_add 9 (m11 * m11 + m22 * m22) (m33 * m33), Int.mul_add 9 (m11 * m11) (m22 * m22)]
    rw [Int.add_mul (m11 + m22) m33 tr, Int.add_mul m11 m22 tr]
    rw [Int.mul_add 6 (m11 * tr + m22 * tr) (m33 * tr), Int.mul_add 6 (m11 * tr) (m22 * tr)]
    have hc : forall x1 x2 x3 t y1 y2 y3 : Int,
        (x1 + t - y1) + (x2 + t - y2) + (x3 + t - y3) + 3 * t = (x1 + x2 + x3) + (6 * t - (y1 + y2 + y3)) := by
      intro x1 x2 x3 t y1 y2 y3
      rw [@Int.sub_eq_add_neg (x1 + t) y1, @Int.sub_eq_add_neg (x2 + t) y2, @Int.sub_eq_add_neg (x3 + t) y3]
      rw [@Int.sub_eq_add_neg (6 * t) (y1 + y2 + y3), @Int.neg_add (y1 + y2) y3, @Int.neg_add y1 y2]
      have h3t : 3 * t + (t + (t + t)) = 6 * t := by
        have h2a : t + (t + t) = 3 * t := by
          have h3 : (3 : Int) = 1 + 2 := rfl
          rw [h3, Int.add_mul 1 2 t, Int.one_mul t, Int.two_mul t]
        rw [h2a, <- Int.two_mul (3 * t), <- Int.mul_assoc 2 3 t]
        rfl
      -- regroup cleanly via paired associativity
      have hg : ((x1 + t + -y1) + (x2 + t + -y2) + (x3 + t + -y3)) + 3 * t =
          ((x1 + x2 + x3) + (3 * t + (t + (t + t)))) + (-y1 + -y2 + -y3) := by
        have h4 : forall a b c d : Int, (a + b) + (c + d) = (a + c) + (b + d) := by
          intro a b c d
          rw [Int.add_assoc a b (c + d), Int.add_comm b (c + d), Int.add_assoc c d b]
          rw [Int.add_comm d b, <- Int.add_assoc a c (b + d)]
        rw [h4 (x1 + t) (-y1) (x2 + t) (-y2)]
        rw [h4 ((x1 + t) + (x2 + t)) (-y1 + -y2) (x3 + t) (-y3)]
        rw [Int.add_assoc ((x1 + t) + (x2 + t) + (x3 + t)) (-y1 + -y2 + -y3) (3 * t)]
        rw [Int.add_comm (-y1 + -y2 + -y3) (3 * t)]
        rw [<- Int.add_assoc ((x1 + t) + (x2 + t) + (x3 + t)) (3 * t) (-y1 + -y2 + -y3)]
        have htpart : (((x1 + t) + (x2 + t)) + (x3 + t)) + 3 * t = (x1 + x2 + x3) + (3 * t + (t + (t + t))) := by
          rw [h4 x1 t x2 t, h4 (x1 + x2) (t + t) x3 t]
          rw [Int.add_assoc (x1 + x2 + x3) (t + t + t) (3 * t), Int.add_comm (t + t + t) (3 * t)]
          rw [Int.add_assoc t t t]
        rw [htpart]
      rw [hg, h3t, Int.add_assoc (x1 + x2 + x3) (6 * t) (-y1 + -y2 + -y3)]
    exact hc (9 * (m11 * m11)) (9 * (m22 * m22)) (9 * (m33 * m33)) (tr * tr)
      (6 * (m11 * tr)) (6 * (m22 * tr)) (6 * (m33 * tr))
  rw [hsum]
  have htr : m11 + m22 + m33 = tr := rfl
  rw [htr, Int.sub_self, Int.add_zero]

theorem totFrob9_pythagoras (m11 m22 m33 m12 : Int) :
    shearFrob9 m11 m22 m33 m12 + 3 * (tensorTr m11 m22 m33 * tensorTr m11 m22 m33) =
      totFrob9 m11 m22 m33 m12 := by
  unfold shearFrob9 totFrob9
  have h2 : 2 * ((3 * m12) * (3 * m12)) = 9 * (2 * (m12 * m12)) := by
    rw [Int.mul_assoc 3 m12 (3 * m12), Int.mul_comm m12 (3 * m12), Int.mul_assoc 3 m12 m12, <- Int.mul_assoc 3 3 (m12 * m12)]
    rw [<- Int.mul_assoc 2 (3 * 3) (m12 * m12), Int.mul_comm 2 (3 * 3), Int.mul_assoc (3 * 3) 2 (m12 * m12)]
    rfl
  rw [Int.add_assoc _ (2 * ((3 * m12) * (3 * m12))) (3 * (tensorTr m11 m22 m33 * tensorTr m11 m22 m33))]
  rw [Int.add_comm (2 * ((3 * m12) * (3 * m12))) (3 * (tensorTr m11 m22 m33 * tensorTr m11 m22 m33))]
  rw [<- Int.add_assoc _ (3 * (tensorTr m11 m22 m33 * tensorTr m11 m22 m33)) (2 * ((3 * m12) * (3 * m12)))]
  rw [totFrob9_sub_bulk_diag m11 m22 m33, h2, <- Int.mul_add 9 _ _]

theorem three_bulkSq_le_totFrob9 (m11 m22 m33 m12 : Int) :
    3 * (tensorTr m11 m22 m33 * tensorTr m11 m22 m33) <= totFrob9 m11 m22 m33 m12 := by
  rw [<- totFrob9_pythagoras m11 m22 m33 m12]
  have h := Int.add_le_add_right (shearFrob9_nonneg m11 m22 m33 m12) (3 * (tensorTr m11 m22 m33 * tensorTr m11 m22 m33))
  rw [Int.zero_add] at h
  exact h

theorem shearFrob9_le_totFrob9 (m11 m22 m33 m12 : Int) :
    shearFrob9 m11 m22 m33 m12 <= totFrob9 m11 m22 m33 m12 := by
  rw [<- totFrob9_pythagoras m11 m22 m33 m12]
  have h := Int.add_le_add_left (Int.mul_nonneg (by decide : (0 : Int) <= 3) (mis_sq_nonneg (tensorTr m11 m22 m33))) (shearFrob9 m11 m22 m33 m12)
  rw [Int.add_zero] at h
  exact h

theorem shearFrob9_pure_shear {m11 m22 m33 m12 : Int} (htr : tensorTr m11 m22 m33 = 0) :
    shearFrob9 m11 m22 m33 m12 = totFrob9 m11 m22 m33 m12 := by
  rw [<- totFrob9_pythagoras m11 m22 m33 m12, htr, Int.mul_zero 0, Int.mul_zero 3, Int.add_zero]

theorem shearFrob9_diag_symm (m11 m22 m33 m12 : Int) :
    shearFrob9 m22 m11 m33 m12 = shearFrob9 m11 m22 m33 m12 := by
  unfold shearFrob9
  rw [tensorTr_perm m11 m22 m33]
  rw [Int.add_comm (shearPart m22 (tensorTr m11 m22 m33) * shearPart m22 (tensorTr m11 m22 m33))
    (shearPart m11 (tensorTr m11 m22 m33) * shearPart m11 (tensorTr m11 m22 m33))]

end MisCharmShearBulk
