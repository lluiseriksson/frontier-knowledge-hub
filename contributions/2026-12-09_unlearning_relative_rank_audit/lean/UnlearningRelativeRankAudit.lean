/-
  arXiv:2612.10811 — Unlearning Relative-Rank Pairwise Audit Score & Window Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace UnlearningRelativeRankAudit

def hingePlus (x : Int) : Int := if _ : 0 <= x then x else 0

def rankAudit (piU piR : Int) : Int := hingePlus (piU - piR)

def meanSum2 (g1 g2 : Int) : Int := g1 + g2

def logitGap (zY zV : Int) : Int := zY - zV

theorem hingePlus_nonneg (x : Int) : 0 <= hingePlus x := by
  unfold hingePlus
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl 0

theorem hingePlus_ge_arg (x : Int) : x <= hingePlus x := by
  unfold hingePlus
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl x
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total x 0 with
    | Or.inl hx0 => exact hx0
    | Or.inr h0x => exact False.elim (h h0x)

theorem hingePlus_zero_of_nonpos {x : Int} (h : x <= 0) : hingePlus x = 0 := by
  unfold hingePlus
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue hp => rw [dite_eq_left hp]; exact Int.le_antisymm h hp
  | isFalse hp => rw [dite_eq_right hp]

theorem hingePlus_idempotent (x : Int) : hingePlus (hingePlus x) = hingePlus x := by
  unfold hingePlus
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue hx =>
    rw [dite_eq_left hx, dite_eq_left hx]
  | isFalse hx =>
    rw [dite_eq_right hx, dite_eq_left (Int.le_refl 0)]

theorem hingePlus_mono {x1 x2 : Int} (h : x1 <= x2) : hingePlus x1 <= hingePlus x2 := by
  unfold hingePlus
  match (inferInstance : Decidable (0 <= x1)) with
  | isTrue h1 =>
    rw [dite_eq_left h1]
    have h2 : 0 <= x2 := Int.le_trans h1 h
    rw [dite_eq_left h2]
    exact h
  | isFalse h1 =>
    rw [dite_eq_right h1]
    match (inferInstance : Decidable (0 <= x2)) with
    | isTrue h2 => rw [dite_eq_left h2]; exact h2
    | isFalse h2 => rw [dite_eq_right h2]; exact Int.le_refl 0

theorem hingePlus_le_upper {x hi : Int} (h0 : 0 <= hi) (hx : x <= hi) : hingePlus x <= hi := by
  unfold hingePlus
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue hp => rw [dite_eq_left hp]; exact hx
  | isFalse hp => rw [dite_eq_right hp]; exact h0

theorem rankAudit_nonneg (piU piR : Int) : 0 <= rankAudit piU piR :=
  hingePlus_nonneg (piU - piR)

theorem rankAudit_zero_unlearned {piU piR : Int} (h : piU <= piR) : rankAudit piU piR = 0 := by
  unfold rankAudit
  apply hingePlus_zero_of_nonpos
  rw [@Int.sub_eq_add_neg piU piR]
  have h1 := Int.add_le_add h (Int.neg_le_neg (Int.le_refl piR))
  rw [Int.add_right_neg] at h1
  exact h1

theorem rankAudit_self (pi : Int) : rankAudit pi pi = 0 := by
  unfold rankAudit
  rw [Int.sub_self]
  exact hingePlus_zero_of_nonpos (Int.le_refl 0)

theorem rankAudit_mono_u {u1 u2 piR : Int} (hu : u1 <= u2) :
    rankAudit u1 piR <= rankAudit u2 piR :=
  hingePlus_mono (Int.sub_le_sub_right hu piR)

theorem rankAudit_anti_r {piU r1 r2 : Int} (hr : r1 <= r2) :
    rankAudit piU r2 <= rankAudit piU r1 := by
  unfold rankAudit
  apply hingePlus_mono
  rw [@Int.sub_eq_add_neg piU r2, @Int.sub_eq_add_neg piU r1]
  exact Int.add_le_add_left (Int.neg_le_neg hr) piU

theorem rankAudit_le_diff_bound {piU piR hi : Int} (h0 : 0 <= hi) (h : piU - piR <= hi) :
    rankAudit piU piR <= hi :=
  hingePlus_le_upper h0 h

theorem meanSum2_nonneg {g1 g2 : Int} (h1 : 0 <= g1) (h2 : 0 <= g2) : 0 <= meanSum2 g1 g2 :=
  Int.add_nonneg h1 h2

theorem meanSum2_le_twice_max {hi g1 g2 : Int} (h1 : g1 <= hi) (h2 : g2 <= hi) :
    meanSum2 g1 g2 <= 2 * hi := by
  unfold meanSum2
  rw [Int.two_mul hi]
  exact Int.add_le_add h1 h2

theorem meanSum2_comm (g1 g2 : Int) : meanSum2 g1 g2 = meanSum2 g2 g1 := Int.add_comm g1 g2

theorem meanSum2_zero : meanSum2 0 0 = 0 := rfl

theorem logitGap_skew (zY zV : Int) : logitGap zY zV = -logitGap zV zY := by
  unfold logitGap
  rw [@Int.sub_eq_add_neg zY zV, @Int.sub_eq_add_neg zV zY, @Int.neg_add zV (-zY), Int.neg_neg, Int.add_comm (-zV) zY]

theorem logitGap_mono_target {y1 y2 zV : Int} (hy : y1 <= y2) :
    logitGap y1 zV <= logitGap y2 zV := Int.sub_le_sub_right hy zV

theorem logitGap_anti_comp {zY v1 v2 : Int} (hv : v1 <= v2) :
    logitGap zY v2 <= logitGap zY v1 := by
  unfold logitGap
  rw [@Int.sub_eq_add_neg zY v2, @Int.sub_eq_add_neg zY v1]
  exact Int.add_le_add_left (Int.neg_le_neg hv) zY

theorem logitGap_scale (k zY zV : Int) :
    logitGap (k * zY) (k * zV) = k * logitGap zY zV := (Int.mul_sub k zY zV).symm

end UnlearningRelativeRankAudit
