/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11038
  Kerrigan, Huang & Rainforth — Action-Targeted Experimental Design Bayes Risk Concavity
  (20 theorems, Init-only).
-/

namespace ActionDesignEvsiConcavity

def expLoss2 (w1 w2 l1 l2 : Int) : Int := w1 * l1 + w2 * l2

def evsiGap (priorR postR : Int) : Int := priorR - postR

theorem bayes_inf_superadd {m1 m2 a1 a2 b1 b2 : Int}
    (ha1 : m1 <= a1) (hb1 : m1 <= b1) (ha2 : m2 <= a2) (hb2 : m2 <= b2) :
    m1 + m2 <= a1 + a2 /\ m1 + m2 <= b1 + b2 :=
  And.intro (Int.add_le_add ha1 ha2) (Int.add_le_add hb1 hb2)

theorem expLoss2_inf_concavity {w1 w2 m1 m2 a1 a2 b1 b2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (ha1 : m1 <= a1) (hb1 : m1 <= b1) (ha2 : m2 <= a2) (hb2 : m2 <= b2) :
    expLoss2 w1 w2 m1 m2 <= expLoss2 w1 w2 a1 a2 /\ expLoss2 w1 w2 m1 m2 <= expLoss2 w1 w2 b1 b2 := by
  unfold expLoss2
  exact And.intro
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left ha1 hw1) (Int.mul_le_mul_of_nonneg_left ha2 hw2))
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hb1 hw1) (Int.mul_le_mul_of_nonneg_left hb2 hw2))

theorem evsiGap_nonneg {priorR postR : Int} (h : postR <= priorR) : 0 <= evsiGap priorR postR :=
  Int.sub_nonneg_of_le h

theorem evsiGap_zero (r : Int) : evsiGap r r = 0 := by
  unfold evsiGap
  exact Int.sub_self r

theorem evsiGap_zero_info {w1 w2 a1 a2 : Int} :
    evsiGap (expLoss2 w1 w2 a1 a2) (expLoss2 w1 w2 a1 a2) = 0 :=
  evsiGap_zero _

theorem expLoss2_const (w1 w2 c d : Int) (hw : w1 + w2 = d) : expLoss2 w1 w2 c c = d * c := by
  unfold expLoss2
  rw [<- Int.add_mul w1 w2 c, hw]

theorem expLoss2_add (w1 w2 a1 b1 a2 b2 : Int) :
    expLoss2 w1 w2 (a1 + b1) (a2 + b2) = expLoss2 w1 w2 a1 a2 + expLoss2 w1 w2 b1 b2 := by
  unfold expLoss2
  rw [Int.mul_add w1 a1 b1, Int.mul_add w2 a2 b2]
  rw [Int.add_assoc (w1 * a1) (w1 * b1) (w2 * a2 + w2 * b2), Int.add_comm (w1 * b1) (w2 * a2 + w2 * b2)]
  rw [Int.add_assoc (w2 * a2) (w2 * b2) (w1 * b1), Int.add_comm (w2 * b2) (w1 * b1)]
  rw [<- Int.add_assoc (w1 * a1) (w2 * a2) (w1 * b1 + w2 * b2)]

theorem expLoss2_scale_l (c w1 w2 l1 l2 : Int) :
    expLoss2 w1 w2 (c * l1) (c * l2) = c * expLoss2 w1 w2 l1 l2 := by
  unfold expLoss2
  rw [<- Int.mul_assoc w1 c l1, Int.mul_comm w1 c, Int.mul_assoc c w1 l1]
  rw [<- Int.mul_assoc w2 c l2, Int.mul_comm w2 c, Int.mul_assoc c w2 l2]
  rw [<- Int.mul_add c (w1 * l1) (w2 * l2)]

theorem expLoss2_scale_w (c w1 w2 l1 l2 : Int) :
    expLoss2 (c * w1) (c * w2) l1 l2 = c * expLoss2 w1 w2 l1 l2 := by
  unfold expLoss2
  rw [Int.mul_assoc c w1 l1, Int.mul_assoc c w2 l2, <- Int.mul_add c (w1 * l1) (w2 * l2)]

theorem expLoss2_nonneg {w1 w2 l1 l2 : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hl1 : 0 <= l1) (hl2 : 0 <= l2) :
    0 <= expLoss2 w1 w2 l1 l2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hl1) (Int.mul_nonneg hw2 hl2)

theorem expLoss2_mono_l {w1 w2 a1 b1 a2 b2 : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : a1 <= b1) (h2 : a2 <= b2) :
    expLoss2 w1 w2 a1 a2 <= expLoss2 w1 w2 b1 b2 := by
  unfold expLoss2
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem expLoss2_ge_min {w1 w2 m l1 l2 : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : m <= l1) (h2 : m <= l2) :
    (w1 + w2) * m <= expLoss2 w1 w2 l1 l2 := by
  rw [<- expLoss2_const w1 w2 m (w1 + w2) rfl]
  exact expLoss2_mono_l hw1 hw2 h1 h2

theorem expLoss2_le_max {w1 w2 m l1 l2 : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : l1 <= m) (h2 : l2 <= m) :
    expLoss2 w1 w2 l1 l2 <= (w1 + w2) * m := by
  rw [<- expLoss2_const w1 w2 m (w1 + w2) rfl]
  exact expLoss2_mono_l hw1 hw2 h1 h2

theorem evsiGap_mono_prior {p1 p2 postR : Int} (hp : p1 <= p2) :
    evsiGap p1 postR <= evsiGap p2 postR :=
  Int.sub_le_sub_right hp postR

theorem evsiGap_anti_post {priorR r1 r2 : Int} (hr : r1 <= r2) :
    evsiGap priorR r2 <= evsiGap priorR r1 :=
  Int.sub_le_sub_left hr priorR

theorem evsiGap_le_prior {priorR postR : Int} (hp : 0 <= postR) :
    evsiGap priorR postR <= priorR := by
  unfold evsiGap
  have h := Int.sub_le_sub_left hp priorR
  rw [Int.sub_zero] at h
  exact h

theorem evsiGap_add_chain (r0 r1 r2 : Int) : evsiGap r0 r1 + evsiGap r1 r2 = evsiGap r0 r2 := by
  unfold evsiGap
  rw [@Int.sub_eq_add_neg r0 r1, @Int.sub_eq_add_neg r1 r2, Int.add_comm r1 (-r2)]
  rw [Int.add_assoc r0 (-r1) (-r2 + r1), Int.add_comm (-r2) r1]
  rw [<- Int.add_assoc (-r1) r1 (-r2), Int.add_left_neg, Int.zero_add, <- @Int.sub_eq_add_neg r0 r2]

theorem expLoss2_swap (w1 w2 l1 l2 : Int) : expLoss2 w2 w1 l2 l1 = expLoss2 w1 w2 l1 l2 := by
  unfold expLoss2
  exact Int.add_comm (w2 * l2) (w1 * l1)

theorem expLoss2_zero_w2 (w1 l1 l2 : Int) : expLoss2 w1 0 l1 l2 = w1 * l1 := by
  unfold expLoss2
  rw [Int.zero_mul, Int.add_zero]

theorem expLoss2_zero_w1 (w2 l1 l2 : Int) : expLoss2 0 w2 l1 l2 = w2 * l2 := by
  unfold expLoss2
  rw [Int.zero_mul, Int.zero_add]

end ActionDesignEvsiConcavity
