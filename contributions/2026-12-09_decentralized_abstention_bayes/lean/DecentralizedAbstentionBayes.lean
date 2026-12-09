/-
  arXiv:2612.10746 — Decentralized Abstention Bayes Posterior & Report Channel Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DecentralizedAbstentionBayes

def postNum (rho l1 : Int) : Int := rho * l1
def postDen (s rho l1 l0 : Int) : Int := rho * l1 + (s - rho) * l0
def repGap (s eta1 eta0 : Int) : Int := (s - eta1) - eta0

theorem post_shift_identity (s rho l1 l0 : Int) :
    postNum rho l1 * s - rho * postDen s rho l1 l0 = rho * ((s - rho) * (l1 - l0)) := by
  unfold postNum postDen
  have hl : rho * l1 * s - rho * (rho * l1 + (s - rho) * l0) =
      (rho * l1 * s - rho * (rho * l1)) - rho * ((s - rho) * l0) := by
    rw [Int.mul_add rho (rho * l1) ((s - rho) * l0)]
    have hs1 : (rho * l1 * s - (rho * (rho * l1) + rho * ((s - rho) * l0))) =
        rho * l1 * s + -(rho * (rho * l1) + rho * ((s - rho) * l0)) := Int.sub_eq_add_neg
    have hs2 : rho * l1 * s - rho * (rho * l1) - rho * ((s - rho) * l0) =
        rho * l1 * s + -(rho * (rho * l1)) + -(rho * ((s - rho) * l0)) := by
      have a1 : rho * l1 * s - rho * (rho * l1) = rho * l1 * s + -(rho * (rho * l1)) := Int.sub_eq_add_neg
      rw [a1]
      exact Int.sub_eq_add_neg
    rw [hs1, hs2, Int.neg_add, Int.add_assoc (rho * l1 * s) (-(rho * (rho * l1))) (-(rho * ((s - rho) * l0)))]
  have h1 : rho * l1 * s - rho * (rho * l1) = rho * ((s - rho) * l1) := by
    rw [Int.mul_assoc rho l1 s, Int.mul_comm l1 s, ← Int.mul_assoc rho s l1]
    rw [← Int.mul_assoc rho rho l1, ← Int.sub_mul, ← Int.mul_sub rho s rho, Int.mul_assoc rho (s - rho) l1]
  have h2 : rho * ((s - rho) * l1) - rho * ((s - rho) * l0) = rho * ((s - rho) * (l1 - l0)) := by
    rw [← Int.mul_sub, ← Int.mul_sub]
  rw [hl, h1, h2]

theorem post_shift_pos {s rho l1 l0 : Int} (hr : 0 < rho) (hrs : rho < s) (hl : l0 < l1) :
    0 < postNum rho l1 * s - rho * postDen s rho l1 l0 := by
  rw [post_shift_identity]
  exact Int.mul_pos hr (Int.mul_pos (Int.sub_pos.mpr hrs) (Int.sub_pos.mpr hl))

theorem post_shift_nonneg {s rho l1 l0 : Int} (hr : 0 <= rho) (hrs : rho <= s) (hl : l0 <= l1) :
    0 <= postNum rho l1 * s - rho * postDen s rho l1 l0 := by
  rw [post_shift_identity]
  exact Int.mul_nonneg hr (Int.mul_nonneg (Int.sub_nonneg.mpr hrs) (Int.sub_nonneg.mpr hl))

theorem post_num_le_den {s rho l1 l0 : Int} (_hr0 : 0 <= rho) (hrs : rho <= s) (hl0 : 0 <= l0) :
    postNum rho l1 <= postDen s rho l1 l0 := by
  unfold postNum postDen
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.sub_nonneg.mpr hrs) hl0)

theorem post_den_pos {s rho l1 l0 : Int}
    (hr : 0 < rho) (hrs : rho < s) (hl1 : 0 < l1) (hl0 : 0 <= l0) :
    0 < postDen s rho l1 l0 := by
  unfold postDen
  exact Int.add_pos_of_pos_of_nonneg (Int.mul_pos hr hl1) (Int.mul_nonneg (Int.sub_nonneg.mpr (Int.le_of_lt hrs)) hl0)

theorem post_equal_likelihoods (s rho l : Int) : postDen s rho l l = s * l := by
  unfold postDen
  rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm rho s, Int.add_sub_cancel]

theorem post_zero_prior (_s l1 _l0 : Int) : postNum 0 l1 = 0 := Int.zero_mul l1

theorem post_den_zero_prior (s _l1 l0 : Int) : postDen s 0 l1 l0 = s * l0 := by
  unfold postDen
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem post_den_full_prior (s l1 _l0 : Int) : postDen s s l1 l0 = s * l1 := by
  unfold postDen
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem post_den_nonneg {s rho l1 l0 : Int} (hr : 0 <= rho) (hrs : rho <= s) (hl1 : 0 <= l1) (hl0 : 0 <= l0) :
    0 <= postDen s rho l1 l0 := by
  unfold postDen
  exact Int.add_nonneg (Int.mul_nonneg hr hl1) (Int.mul_nonneg (Int.sub_nonneg.mpr hrs) hl0)

theorem post_complement (s rho l1 l0 : Int) :
    postDen s rho l1 l0 - postNum rho l1 = (s - rho) * l0 := by
  unfold postDen postNum
  rw [Int.add_comm (rho * l1) ((s - rho) * l0), Int.add_sub_cancel]

theorem post_monotone_l1 {s rho l1a l1b l0 : Int} (hr : 0 <= rho) (hl : l1a <= l1b) :
    postDen s rho l1a l0 <= postDen s rho l1b l0 := by
  unfold postDen
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hl hr) ((s - rho) * l0)

theorem post_monotone_l0 {s rho l1 l0a l0b : Int} (hrs : rho <= s) (hl : l0a <= l0b) :
    postDen s rho l1 l0a <= postDen s rho l1 l0b := by
  unfold postDen
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hl (Int.sub_nonneg.mpr hrs)) (rho * l1)

theorem rep_gap_symm (s e1 e0 : Int) : repGap s e1 e0 = repGap s e0 e1 := by
  unfold repGap
  rw [Int.sub_sub, Int.sub_sub, Int.add_comm e1 e0]

theorem rep_gap_pos {s e1 e0 : Int} (h : e1 + e0 < s) : 0 < repGap s e1 e0 := by
  unfold repGap
  rw [Int.sub_sub]
  exact Int.sub_pos.mpr h

theorem rep_gap_nonneg {s e1 e0 : Int} (h : e1 + e0 <= s) : 0 <= repGap s e1 e0 := by
  unfold repGap
  rw [Int.sub_sub]
  exact Int.sub_nonneg.mpr h

theorem rep_gap_zero_noise (s : Int) : repGap s 0 0 = s := by
  unfold repGap
  rw [Int.sub_zero, Int.sub_zero]

theorem rep_gap_antitone {s e1a e1b e0a e0b : Int} (h1 : e1a <= e1b) (h0 : e0a <= e0b) :
    repGap s e1b e0b <= repGap s e1a e0a := by
  unfold repGap
  rw [Int.sub_sub, Int.sub_sub]
  exact Int.sub_le_sub_left (Int.add_le_add h1 h0) s

theorem rep_gap_le_scale {s e1 e0 : Int} (h1 : 0 <= e1) (h0 : 0 <= e0) :
    repGap s e1 e0 <= s := by
  unfold repGap
  rw [Int.sub_sub]
  exact Int.sub_le_self s (Int.add_nonneg h1 h0)

theorem voi_gain_nonneg {eAfter eBefore : Int} (h : eBefore <= eAfter) :
    0 <= eAfter - eBefore := Int.sub_nonneg.mpr h

end DecentralizedAbstentionBayes
