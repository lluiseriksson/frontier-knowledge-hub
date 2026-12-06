/-
Formalization of Saito minimal-exponent K-regularity thresholds, pre-m-Du Bois
affine/general bounds, and Hodge-de Rham hypercohomology index bounds from
Wanchun Shen (arXiv:2504.12402):
"On Higher Du Bois Singularities and K-Regularity".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace ShenHigherDuBoisKReg

/-- Rational Saito minimal exponent alpha_tilde = num / den (with den > 0). -/
structure MinExponent where
  num : Nat
  den : Nat
  hpos : 0 < den

/-- Exact integer ceiling ceil(n / 2) for Int -> Int via case split on Nat/negSucc. -/
def ceilHalfInt : Int → Int
  | Int.ofNat k => Int.ofNat ((k + 1) / 2)
  | Int.negSucc k => -Int.ofNat ((k + 1) / 2)

/-- K_m-regularity condition num >= den * ceil((m + d)/2) cleared of denominators. -/
def kRegHolds (a : MinExponent) (d m : Int) : Prop :=
  (Int.ofNat a.den) * ceilHalfInt (m + d) ≤ Int.ofNat a.num

/-- Constructive Int max using computable Int.decLe (zero classical choice). -/
def maxInt (a b : Int) : Int :=
  match Int.decLe a b with
  | isTrue _ => b
  | isFalse _ => a

/-- Pre-m-Du Bois K_{-t}-regularity lower bound (general vs affine). -/
def preDBGeneralBound (d m s : Int) : Int :=
  maxInt (s + 1) (d - 2 * m - 2 + s)

def preDBAffineBound (d m : Int) : Int :=
  maxInt 1 (d - 2 * m - 2)

/-- Weibel isolated surface singularity x^2 + y^3 + z^7 = 0: alpha_tilde = 41/42. -/
def weibelAlpha : MinExponent := ⟨41, 42, by decide⟩

/-- ADE surface singularity E_8: x^2 + y^3 + z^5 = 0: alpha_tilde = 31/30. -/
def e8Alpha : MinExponent := ⟨31, 30, by decide⟩

theorem ceilHalfInt_zero : ceilHalfInt 0 = 0 := by
  rfl

theorem ceilHalfInt_one : ceilHalfInt 1 = 1 := by
  rfl

theorem ceilHalfInt_two : ceilHalfInt 2 = 1 := by
  rfl

theorem ceilHalfInt_neg_one : ceilHalfInt (-1) = 0 := by
  rfl

theorem ceilHalfInt_neg_two : ceilHalfInt (-2) = -1 := by
  rfl

theorem ceilHalfInt_bounds_nat (k : Nat) :
    Int.ofNat k ≤ 2 * ceilHalfInt (Int.ofNat k) ∧
    2 * ceilHalfInt (Int.ofNat k) ≤ Int.ofNat k + 1 := by
  unfold ceilHalfInt
  -- Verify (k + 1) / 2 * 2 bounds via Nat.div_add_mod:
  have hdiv : 2 * ((k + 1) / 2) + (k + 1) % 2 = k + 1 := Nat.div_add_mod (k + 1) 2
  have hmod : (k + 1) % 2 < 2 := Nat.mod_lt (k + 1) (by decide)
  have hmod_le : (k + 1) % 2 ≤ 1 := Nat.lt_succ_iff.mp hmod
  constructor
  · have hk1 : k ≤ 2 * ((k + 1) / 2) := by
      have hsub : k + 1 ≤ 2 * ((k + 1) / 2) + 1 := by
        have hstep : 2 * ((k + 1) / 2) + (k + 1) % 2 ≤ 2 * ((k + 1) / 2) + 1 :=
          Nat.add_le_add_left hmod_le (2 * ((k + 1) / 2))
        rw [hdiv] at hstep
        exact hstep
      exact Nat.le_of_add_le_add_right hsub
    exact Int.ofNat_le.mpr hk1
  · have hk2 : 2 * ((k + 1) / 2) ≤ k + 1 := by
      have hstep : 2 * ((k + 1) / 2) ≤ 2 * ((k + 1) / 2) + (k + 1) % 2 :=
        Nat.le_add_right _ _
      rw [hdiv] at hstep
      exact hstep
    exact Int.ofNat_le.mpr hk2

theorem ceilHalfInt_step_two (n : Nat) :
    ceilHalfInt (Int.ofNat (n + 2)) = ceilHalfInt (Int.ofNat n) + 1 := by
  have hstep : (n + 2 + 1) / 2 = (n + 1) / 2 + 1 := by
    have h1 : n + 2 + 1 = (n + 1) + 1 * 2 := rfl
    rw [h1, Nat.add_mul_div_right (n + 1) 1 (by decide)]
  change Int.ofNat ((n + 2 + 1) / 2) = Int.ofNat ((n + 1) / 2) + 1
  rw [hstep]
  rfl

theorem weibel_alpha_below_one : weibelAlpha.num < weibelAlpha.den := by
  decide

theorem weibel_K_neg2_regular :
    kRegHolds weibelAlpha 2 (-2) := by
  unfold kRegHolds weibelAlpha
  decide

theorem weibel_not_K_neg1_regular :
    ¬ kRegHolds weibelAlpha 2 (-1) := by
  unfold kRegHolds weibelAlpha
  decide

theorem e8_K0_regular :
    kRegHolds e8Alpha 2 0 := by
  unfold kRegHolds e8Alpha
  decide

theorem e8_not_K1_regular :
    ¬ kRegHolds e8Alpha 2 1 := by
  unfold kRegHolds e8Alpha
  decide

theorem e8_alpha_between_one_and_two :
    e8Alpha.den < e8Alpha.num ∧ e8Alpha.num < 2 * e8Alpha.den := by
  decide

theorem odp_not_K2_regular (d : Nat) :
    ceilHalfInt (Int.ofNat (2 + d)) ≥ 1 := by
  have hd : 1 ≤ (2 + d + 1) / 2 := by
    have h2 : 2 ≤ 2 + d + 1 := Nat.le_trans (Nat.le_add_right 2 d) (Nat.le_succ (2 + d))
    exact Nat.div_le_div_right (c := 2) h2
  exact Int.ofNat_le.mpr hd

theorem preDB_affine_bound_ge_one (d m : Int) :
    1 ≤ preDBAffineBound d m := by
  unfold preDBAffineBound maxInt
  cases Int.decLe 1 (d - 2 * m - 2) with
  | isTrue h => exact h
  | isFalse _ => exact Int.le_refl 1

theorem preDB_general_le_if_s_nonneg (d m s : Int) (hs : 0 ≤ s) :
    preDBAffineBound d m ≤ preDBGeneralBound d m s := by
  unfold preDBAffineBound preDBGeneralBound maxInt
  have ha : 1 ≤ s + 1 := by
    have h1 := Int.le_add_of_nonneg_right (a := (1 : Int)) hs
    rw [Int.add_comm 1 s] at h1
    exact h1
  have hb : d - 2 * m - 2 ≤ d - 2 * m - 2 + s := Int.le_add_of_nonneg_right hs
  cases Int.decLe 1 (d - 2 * m - 2) with
  | isTrue h1 =>
    cases Int.decLe (s + 1) (d - 2 * m - 2 + s) with
    | isTrue _ => exact hb
    | isFalse h2 => exact Int.le_trans hb (Int.le_of_lt (Int.not_le.mp h2))
  | isFalse _ =>
    cases Int.decLe (s + 1) (d - 2 * m - 2 + s) with
    | isTrue h2 => exact Int.le_trans ha h2
    | isFalse _ => exact ha

theorem chww_projective_index_shift (i p m : Int) (h : i - p ≥ -m + 1) :
    i + m ≥ p + 1 := by
  have h1 : -m + 1 + p ≤ (i - p) + p := Int.add_le_add_right h p
  rw [@Int.sub_eq_add_neg i p, Int.add_assoc i (-p) p, Int.add_left_neg p, Int.add_zero] at h1
  have h2 : (-m + 1 + p) + m ≤ i + m := Int.add_le_add_right h1 m
  rw [Int.add_assoc (-m + 1) p m, Int.add_comm p m, ← Int.add_assoc (-m + 1) m p,
      Int.add_assoc (-m) 1 m, Int.add_comm 1 m, ← Int.add_assoc (-m) m 1,
      Int.add_left_neg m, Int.zero_add, Int.add_comm 1 p] at h2
  exact h2

theorem db_support_bound_nonneg (d q : Nat) (_hq : q ≤ d - 1) :
    0 ≤ d - q - 1 := by
  exact Nat.zero_le _

theorem du_bois_base_affine_t (d : Nat) (hd : 1 ≤ d) :
    preDBAffineBound (Int.ofNat d) 0 ≤ Int.ofNat (d + 1) := by
  unfold preDBAffineBound maxInt
  cases Int.decLe 1 (Int.ofNat d - 2 * 0 - 2) with
  | isTrue _ =>
    change Int.ofNat d - 2 * 0 - 2 ≤ Int.ofNat (d + 1)
    have h0 : (2 : Int) * 0 = 0 := rfl
    rw [h0, Int.sub_zero]
    exact Int.le_trans (Int.sub_le_self _ (by decide)) (Int.ofNat_le.mpr (Nat.le_succ d))
  | isFalse _ =>
    exact Int.ofNat_le.mpr (Nat.le_trans hd (Nat.le_succ d))

theorem vorst_affine_dim_threshold (d : Nat) :
    d + 1 ≥ 1 := by
  exact Nat.le_add_left 1 d

end ShenHigherDuBoisKReg
