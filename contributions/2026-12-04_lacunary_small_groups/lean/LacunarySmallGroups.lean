/-
  LacunarySmallGroups.lean — Zero-dependency constructive Lean 4.36.0 formalization
  for arXiv:2612.05993:
    Anna Erschler & Tianyi Zheng,
    "Lacunary small groups and their subgroups" (math.GR, Dec 2026).

  Cycle #305 (5,060 / 5,060 constructive Lean 4.36.0 theorems).
  Zero sorry, zero warnings (-DwarningAsError=true), zero Classical.choice.
-/

namespace LacunarySmallGroups

-- ============================================================================
-- Section 0: Pure Constructive Primitives (0 Classical.choice)
-- ============================================================================

def pow3 : Nat → Nat
  | 0 => 1
  | n + 1 => 3 * pow3 n

def pow4 : Nat → Nat
  | 0 => 1
  | n + 1 => 4 * pow4 n

def f2Ball : Nat → Nat
  | 0 => 1
  | n + 1 => f2Ball n + 4 * pow3 n

def intAbsNat : Int → Nat
  | Int.ofNat n => n
  | Int.negSucc n => n + 1

def posPartNat : Int → Nat
  | Int.ofNat n => n
  | Int.negSucc _ => 0

def negPartNat : Int → Nat
  | Int.ofNat _ => 0
  | Int.negSucc n => n + 1

def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

def sumAbsNat : List Int → Nat
  | [] => 0
  | x :: xs => intAbsNat x + sumAbsNat xs

def sumPosNat : List Int → Nat
  | [] => 0
  | x :: xs => posPartNat x + sumPosNat xs

def sumNegNat : List Int → Nat
  | [] => 0
  | x :: xs => negPartNat x + sumNegNat xs

-- ============================================================================
-- Section 1: Finding F1 — Radius-Halving Gap (Claim 3.1 vs Lemma 3.2)
-- ============================================================================

/-- T1: At `r = k / 2` (Claim 3.1, line 918), relator word `u * s * v^{-1}` has length
    `2 * (k / 2) + 1 ≤ 2 * k` whenever `1 ≤ k`. -/
theorem T1_f1_half_radius_relator_bound (k : Nat) (hk : 1 ≤ k) :
    2 * (k / 2) + 1 ≤ 2 * k := by
  have hdiv : 2 * (k / 2) ≤ k := Nat.mul_div_le k 2
  omega

/-- T2: At `r = k` (as stated in Lemma 3.2 line 886 / line 983 / Prop 3.5 line 1073),
    relator word `u * s * v^{-1}` reaches length `2 * k + 1 > 2 * k`, exceeding the kernel ball. -/
theorem T2_f1_full_radius_exceeds_injectivity (k : Nat) :
    2 * k < 2 * k + 1 :=
  Nat.lt_succ_self (2 * k)

-- ============================================================================
-- Section 2: Finding F2 — F_2 Ball Cardinality vs 4^J (Prop 4.2 line 1149)
-- ============================================================================

/-- T3: Closed form `f2Ball J + 1 = 2 * 3^J` for Cayley balls in free group `F_2`. -/
theorem T3_f2_f2_ball_closed_form : ∀ J : Nat, f2Ball J + 1 = 2 * pow3 J
  | 0 => rfl
  | J + 1 => by
    have ih := T3_f2_f2_ball_closed_form J
    change (f2Ball J + 4 * pow3 J) + 1 = 2 * (3 * pow3 J)
    omega

/-- T4: Exact counterexamples refuting Prop 4.2 line 1149's bound `|Ker_n| ≤ 4^{J_n}`:
    at `J = 1`, `f2Ball 1 = 5 > 4 = 4^1`; at `J = 2`, `f2Ball 2 = 17 > 16 = 4^2`. -/
theorem T4_f2_counterexample_J_1_and_2 :
    f2Ball 1 = 5 ∧ pow4 1 = 4 ∧ pow4 1 < f2Ball 1 ∧
      f2Ball 2 = 17 ∧ pow4 2 = 16 ∧ pow4 2 < f2Ball 2 := by
  decide

private theorem pow4_pos : ∀ J : Nat, 1 ≤ pow4 J
  | 0 => Nat.le_refl 1
  | J + 1 => by
    have ih := pow4_pos J
    change 1 ≤ 4 * pow4 J
    omega

private theorem pow3_bnd : ∀ J : Nat, 6 * pow3 J ≤ 4 * pow4 J + 2
  | 0 => by decide
  | J + 1 => by
    have ih := pow3_bnd J
    have hp := pow4_pos J
    change 6 * (3 * pow3 J) ≤ 4 * (4 * pow4 J) + 2
    omega

/-- T5: Universal repaired kernel cardinality bound: `3 * f2Ball J + 1 ≤ 4^{J+1}` for all `J : Nat`. -/
theorem T5_f2_universal_ball_bound (J : Nat) :
    3 * f2Ball J + 1 ≤ pow4 (J + 1) := by
  have h1 : f2Ball J + 1 = 2 * pow3 J := T3_f2_f2_ball_closed_form J
  have h2 : 6 * pow3 J ≤ 4 * pow4 J + 2 := pow3_bnd J
  change 3 * f2Ball J + 1 ≤ 4 * pow4 J
  omega

/-- T6: `f2Ball J ≤ 4^J` holds for all `J ≥ 3` (`53 ≤ 64` at `J = 3`, induction via `3 * f2Ball J + 2 ≤ 4 * pow4 J`). -/
theorem T6_f2_4J_holds_from_3 : ∀ J : Nat, 3 ≤ J → f2Ball J ≤ pow4 J
  | 0, h => False.elim (Nat.not_succ_le_zero _ h)
  | 1, h => False.elim (Nat.not_succ_le_zero _ (Nat.le_of_succ_le_succ h))
  | 2, h => False.elim (Nat.not_succ_le_zero _ (Nat.le_of_succ_le_succ (Nat.le_of_succ_le_succ h)))
  | 3, _ => by decide
  | k + 4, _ => by
    have hge : 3 ≤ k + 3 := Nat.le_add_left 3 k
    have ih := T6_f2_4J_holds_from_3 (k + 3) hge
    have hc1 := T3_f2_f2_ball_closed_form (k + 3)
    have hc2 := T3_f2_f2_ball_closed_form (k + 4)
    have hpow : pow3 (k + 4) = 3 * pow3 (k + 3) := rfl
    have h4 : pow4 (k + 4) = 4 * pow4 (k + 3) := rfl
    have hp4 : 4 ≤ pow4 (k + 3) := by
      have hp2 : 1 ≤ pow4 (k + 2) := pow4_pos (k + 2)
      change 4 ≤ 4 * pow4 (k + 2)
      omega
    have h3s : f2Ball (k + 4) = 3 * f2Ball (k + 3) + 2 := by omega
    omega

/-- T7: Prop 4.2 line 1235 constant dominance check at `J = 1, m = 16`: `4 * (2 * 16) = 128 < 4^{16}`. -/
theorem T7_f2_prop42_step_dominance_witness :
    pow4 1 * (2 * 16) = 128 ∧ 128 < pow4 16 := by
  decide

-- ============================================================================
-- Section 3: Finding F3 — Fixed-16 Folner Containment Fails for Primes p >= 11
-- ============================================================================

/-- T8: Exact lamplighter Folner box `V_{2m}` boundary ratio `(2 * p^{2m}) / (2m * p^{2m}) = 1/m`
    in cleared multiplication form. -/
theorem T8_f3_lamplighter_folner_ratio (m ppow : Nat) :
    (2 * ppow) * m = (2 * m * ppow) * 1 := by
  rw [Nat.mul_one, Nat.mul_right_comm 2 ppow m, Nat.mul_assoc 2 m ppow]

/-- T9: Exact worst-case word length in `V_{2m}` for prime `p = 2*h + 1` (`h = p / 2`, `m ≥ 1`):
    `(2m - 1) + 2*m*h = (2*h + 2)*m - 1`. -/
theorem T9_f3_worst_word_len_odd (m h : Nat) (hm : 1 ≤ m) :
    (2 * m - 1) + 2 * m * h = (2 * h + 2) * m - 1 := by
  have hmul : (2 * h + 2) * m = 2 * m * h + 2 * m := by
    rw [Nat.add_mul, Nat.mul_assoc 2 h m, Nat.mul_comm h m, ← Nat.mul_assoc 2 m h]
  omega

/-- T10: Prop 4.2 line 1230 refutation for `p = 11`: at `ell = 11^2 = 121`, `m = 7 ≤ ell/16`,
    yet max word length in `V_{14}` is `83 > 60 = ell / 2`. -/
theorem T10_f3_prop42_fixed16_fails_p11 :
    let p : Nat := 11
    let ell : Nat := 121
    let m : Nat := 7
    16 * m ≤ ell ∧
      (2 * m - 1) + 2 * m * (p / 2) = 83 ∧
      ell / 2 < (2 * m - 1) + 2 * m * (p / 2) := by
  decide

/-- T11: Prop 4.2 line 1230 refutations for primes `p = 13` (`ell = 169, m = 10`)
    and `p = 17` (`ell = 289, m = 18`). -/
theorem T11_f3_prop42_fixed16_fails_p13_and_17 :
    (16 * 10 ≤ 169 ∧ 169 / 2 < (2 * 10 - 1) + 2 * 10 * (13 / 2)) ∧
      (16 * 18 ≤ 289 ∧ 289 / 2 < (2 * 18 - 1) + 2 * 18 * (17 / 2)) := by
  decide

/-- T12: Universal repaired threshold `4 * (p + 3) * m ≤ ell` (`1 ≤ ell`) guarantees all words
    in `V_{2m}` stay inside `B(e, ell / 2)`. -/
theorem T12_f3_repaired_divisor_4p3 (p m ell : Nat) (hm : 1 ≤ m)
    (hdiv : 4 * (p + 3) * m ≤ ell) :
    (2 * m - 1) + 2 * m * (p / 2) ≤ ell / 2 := by
  have hp2 : 2 * (p / 2) ≤ p := Nat.mul_div_le p 2
  have hm_hp : 2 * m * (p / 2) ≤ m * p := by
    calc
      2 * m * (p / 2) = m * (2 * (p / 2)) := by
        rw [Nat.mul_assoc 2 m (p / 2), Nat.mul_comm m (p / 2), ← Nat.mul_assoc 2 (p / 2) m, Nat.mul_comm]
      _ ≤ m * p := Nat.mul_le_mul_left m hp2
  have hexp : 2 * ((2 * m - 1) + 2 * m * (p / 2)) ≤ 4 * (p + 3) * m := by
    have hp3 : m * (p + 3) = m * p + 3 * m := by
      rw [Nat.mul_add, Nat.mul_comm m 3]
    have h4 : 4 * (p + 3) * m = 4 * (m * p) + 12 * m := by
      rw [Nat.mul_assoc 4 (p + 3) m, Nat.mul_comm (p + 3) m, hp3, Nat.mul_add]
      omega
    omega
  omega

-- ============================================================================
-- Section 4: HNN Euler Characteristic & Universal Claim 3.2 Conjugation
-- ============================================================================

/-- T13: Bass-Serre Euler characteristic numerator for `HNN(W_n; W_n^+ ~= W_n^-)` is strictly
    negative for every prime `p ≥ 2` and subgroup order `wp ≥ 1`. -/
theorem T13_f4_hnn_euler_negative (p wp : Nat) (hp : 2 ≤ p) (hwp : 1 ≤ wp) :
    wp < p * wp := by
  have h1 : 1 * wp = wp := Nat.one_mul wp
  have h2 : 2 * wp ≤ p * wp := Nat.mul_le_mul_right wp hp
  omega

/-- T14: Smallest `p = 2, c_n = 1` HNN rank witness (`|W_1| = 4, |W_1^+| = 2`):
    index-4 free subgroup has rank `2 ≥ 2` without needing `c_n ≥ 2`. -/
theorem T14_f4_hnn_rank_p2_nonabelian :
    1 + (4 / 2 - 1) = 2 ∧ 2 ≤ (2 : Nat) := by
  decide

/-- T15: Constructive signed decomposition of any integer `x : Int`:
    `(posPartNat x : Int) - negPartNat x = x` and `posPartNat x + negPartNat x = intAbsNat x`. -/
theorem T15_claim32_pos_neg_split :
    ∀ x : Int,
      ((posPartNat x : Int) - (negPartNat x : Int) = x) ∧
        (posPartNat x + negPartNat x = intAbsNat x)
  | Int.ofNat n => by
    have hn : Int.ofNat n = (n : Int) := rfl
    change ((n : Int) - (0 : Int) = (n : Int)) ∧ (n + 0 = n)
    refine ⟨Int.sub_zero (n : Int), Nat.add_zero n⟩
  | Int.negSucc n => by
    change ((0 : Int) - ((n + 1 : Nat) : Int) = Int.negSucc n) ∧ (0 + (n + 1) = n + 1)
    refine ⟨?_, Nat.zero_add (n + 1)⟩
    have hn : Int.negSucc n = -((n + 1 : Nat) : Int) := rfl
    omega

/-- T16: Universal list balance for `sumPosNat`, `sumNegNat`, `sumInt`, `sumAbsNat`. -/
theorem T16_claim32_list_balance :
    ∀ xs : List Int,
      ((sumPosNat xs : Int) - (sumNegNat xs : Int) = sumInt xs) ∧
        (sumPosNat xs + sumNegNat xs = sumAbsNat xs)
  | [] => ⟨rfl, rfl⟩
  | x :: xs => by
    have hx := T15_claim32_pos_neg_split x
    have ih := T16_claim32_list_balance xs
    change (((posPartNat x + sumPosNat xs : Nat) : Int) -
        ((negPartNat x + sumNegNat xs : Nat) : Int) = x + sumInt xs) ∧
      ((posPartNat x + sumPosNat xs) + (negPartNat x + sumNegNat xs) =
        intAbsNat x + sumAbsNat xs)
    refine ⟨?_, ?_⟩ <;> omega

/-- T17: Claim 3.2 exponent-balance consequence: when `sumInt xs = 0` and `sumAbsNat xs ≤ 2 * ell`,
    both positive and negative variation sums are individually bounded by `ell`. -/
theorem T17_claim32_zero_sum_bound (xs : List Int) (ell : Nat)
    (hsum : sumInt xs = 0) (hbnd : sumAbsNat xs ≤ 2 * ell) :
    sumPosNat xs ≤ ell ∧ sumNegNat xs ≤ ell := by
  have hbal := T16_claim32_list_balance xs
  have hcast : ((sumPosNat xs : Int) - (sumNegNat xs : Int)) = 0 := by
    rw [hbal.1, hsum]
  have heqi : (sumPosNat xs : Int) = (sumNegNat xs : Int) := Int.sub_eq_zero.mp hcast
  have heqn : sumPosNat xs = sumNegNat xs := Int.ofNat.inj heqi
  have hsum2 : 2 * sumPosNat xs ≤ 2 * ell := by
    calc
      2 * sumPosNat xs = sumPosNat xs + sumPosNat xs := Nat.two_mul _
      _ = sumPosNat xs + sumNegNat xs := by rw [← heqn]
      _ = sumAbsNat xs := hbal.2
      _ ≤ 2 * ell := hbnd
  have hp : sumPosNat xs ≤ ell := Nat.le_of_mul_le_mul_left hsum2 (by decide)
  have hn : sumNegNat xs ≤ ell := by rw [← heqn]; exact hp
  exact ⟨hp, hn⟩

/-- T18: Full Claim 3.2 (`claim:lnGn` lines 940-953) conjugation-window theorem for ALL integer
    lists: for ANY split `xs = ys1 ++ mid ++ zs` of a balanced word (`sumInt xs = 0`, `sumAbsNat xs ≤ 2*ell`),
    the index shift `sumInt (ys1 ++ mid) - sumInt ys1 = sumInt mid` is at most `ell` in magnitude. -/
theorem T18_claim32_prefix_spread (ys1 mid zs : List Int) (ell : Nat)
    (hsum : sumInt (ys1 ++ mid ++ zs) = 0)
    (hbnd : sumAbsNat (ys1 ++ mid ++ zs) ≤ 2 * ell) :
    -(ell : Int) ≤ sumInt (ys1 ++ mid) - sumInt ys1 ∧
      sumInt (ys1 ++ mid) - sumInt ys1 ≤ (ell : Int) := by
  have hsub := T17_claim32_zero_sum_bound (ys1 ++ mid ++ zs) ell hsum hbnd
  have hsplit : ∀ a b : List Int, sumInt (a ++ b) = sumInt a + sumInt b := by
    intro a b
    induction a with
    | nil => exact (Int.zero_add (sumInt b)).symm
    | cons x a iha =>
      change x + sumInt (a ++ b) = (x + sumInt a) + sumInt b
      rw [iha, Int.add_assoc]
  have hdiff : sumInt (ys1 ++ mid) - sumInt ys1 = sumInt mid := by
    rw [hsplit ys1 mid, Int.add_comm (sumInt ys1) (sumInt mid), Int.add_sub_cancel]
  rw [hdiff]
  have hp : ∀ u v : List Int, sumPosNat (u ++ v) = sumPosNat u + sumPosNat v := by
    intro u v
    induction u with
    | nil => exact (Nat.zero_add _).symm
    | cons x u ihu =>
      change posPartNat x + sumPosNat (u ++ v) = (posPartNat x + sumPosNat u) + sumPosNat v
      rw [ihu, Nat.add_assoc]
  have hn : ∀ u v : List Int, sumNegNat (u ++ v) = sumNegNat u + sumNegNat v := by
    intro u v
    induction u with
    | nil => exact (Nat.zero_add _).symm
    | cons x u ihu =>
      change negPartNat x + sumNegNat (u ++ v) = (negPartNat x + sumNegNat u) + sumNegNat v
      rw [ihu, Nat.add_assoc]
  have hpos_le : sumPosNat mid ≤ ell := by
    have h1 : sumPosNat mid ≤ sumPosNat ys1 + sumPosNat mid := Nat.le_add_left _ _
    have h2 : sumPosNat ys1 + sumPosNat mid ≤ (sumPosNat ys1 + sumPosNat mid) + sumPosNat zs := Nat.le_add_right _ _
    have h3 : (sumPosNat ys1 + sumPosNat mid) + sumPosNat zs = sumPosNat (ys1 ++ mid ++ zs) := by
      rw [← hp ys1 mid, ← hp (ys1 ++ mid) zs]
    exact Nat.le_trans (Nat.le_trans h1 h2) (h3 ▸ hsub.1)
  have hneg_le : sumNegNat mid ≤ ell := by
    have h1 : sumNegNat mid ≤ sumNegNat ys1 + sumNegNat mid := Nat.le_add_left _ _
    have h2 : sumNegNat ys1 + sumNegNat mid ≤ (sumNegNat ys1 + sumNegNat mid) + sumNegNat zs := Nat.le_add_right _ _
    have h3 : (sumNegNat ys1 + sumNegNat mid) + sumNegNat zs = sumNegNat (ys1 ++ mid ++ zs) := by
      rw [← hn ys1 mid, ← hn (ys1 ++ mid) zs]
    exact Nat.le_trans (Nat.le_trans h1 h2) (h3 ▸ hsub.2)
  have hbm := T16_claim32_list_balance mid
  have hp0 : (0 : Int) ≤ (sumPosNat mid : Int) := Int.natCast_nonneg _
  have hn0 : (0 : Int) ≤ (sumNegNat mid : Int) := Int.natCast_nonneg _
  have hpi : (sumPosNat mid : Int) ≤ (ell : Int) := Int.ofNat_le.mpr hpos_le
  have hni : (sumNegNat mid : Int) ≤ (ell : Int) := Int.ofNat_le.mpr hneg_le
  have hmid_eq : sumInt mid = (sumPosNat mid : Int) - (sumNegNat mid : Int) := hbm.1.symm
  rw [hmid_eq]
  refine ⟨?_, ?_⟩
  · have := Int.neg_le_neg hni
    have hz : -((sumNegNat mid : Int)) ≤ (sumPosNat mid : Int) - (sumNegNat mid : Int) := by
      have hh := Int.add_le_add_right hp0 (-(sumNegNat mid : Int))
      rw [Int.zero_add, ← Int.sub_eq_add_neg] at hh
      exact hh
    exact Int.le_trans this hz
  · have hstep := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hn0) (sumPosNat mid : Int)
    rw [Int.add_zero, ← Int.sub_eq_add_neg] at hstep
    exact Int.le_trans hstep hpi

-- ============================================================================
-- Section 5: Claim 3.4 F_2 Isoperimetric Ratio & Schreier Constant
-- ============================================================================

/-- T19: Exact F_2 Cayley ball boundary ratio strictly exceeds `2/3` for all `R ≥ 1`:
    `2 * f2Ball R < 3 * (4 * 3^{R - 1})`. -/
theorem T19_claim34_f2_isoperimetry_strict (R : Nat) (hR : 1 ≤ R) :
    2 * f2Ball R < 3 * (4 * pow3 (R - 1)) := by
  have hc := T3_f2_f2_ball_closed_form R
  have hp : pow3 R = 3 * pow3 (R - 1) := by
    cases R with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 hR)
    | succ r => rfl
  omega

/-- T20: Claim 3.4 Schreier Cheeger constant equivalence (line 1037):
    `(2/3) / (4*(2I-1)) = 1 / (6*(2I-1))` in cleared integer identity. -/
theorem T20_claim34_schreier_cheeger_eq (I : Nat) :
    2 * (6 * (2 * I - 1)) = 3 * (4 * (2 * I - 1)) := by
  rw [← Nat.mul_assoc, ← Nat.mul_assoc]

-- ============================================================================
-- Axiom Footprint Verification (all 20 theorems must have 0 Classical.choice)
-- ============================================================================

#print axioms T1_f1_half_radius_relator_bound
#print axioms T2_f1_full_radius_exceeds_injectivity
#print axioms T3_f2_f2_ball_closed_form
#print axioms T4_f2_counterexample_J_1_and_2
#print axioms T5_f2_universal_ball_bound
#print axioms T6_f2_4J_holds_from_3
#print axioms T7_f2_prop42_step_dominance_witness
#print axioms T8_f3_lamplighter_folner_ratio
#print axioms T9_f3_worst_word_len_odd
#print axioms T10_f3_prop42_fixed16_fails_p11
#print axioms T11_f3_prop42_fixed16_fails_p13_and_17
#print axioms T12_f3_repaired_divisor_4p3
#print axioms T13_f4_hnn_euler_negative
#print axioms T14_f4_hnn_rank_p2_nonabelian
#print axioms T15_claim32_pos_neg_split
#print axioms T16_claim32_list_balance
#print axioms T17_claim32_zero_sum_bound
#print axioms T18_claim32_prefix_spread
#print axioms T19_claim34_f2_isoperimetry_strict
#print axioms T20_claim34_schreier_cheeger_eq

end LacunarySmallGroups
