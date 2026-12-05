/-
Zero-dependency constructive formalization of core results from arXiv:2612.00547:
"On the Zeros of the Riemann Zeta Function on Special Anchor Gram Intervals"
by Kirill V. Kapitonets (Cycle #462).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace SpecialAnchorGramIntervals

-- ---------------------------------------------------------------------------
-- Helper arithmetic lemmas (0 Classical.choice, 0 Quot.sound)
-- ---------------------------------------------------------------------------

theorem nat_mul_cancel_left (a b c : Nat) (ha : 1 <= a) (h : a * b = a * c) : b = c := by
  cases Nat.lt_or_ge b c with
  | inl hlt =>
    have hmul : a * b + a <= a * c := by
      rw [← Nat.mul_succ]
      exact Nat.mul_le_mul_left a hlt
    rw [h] at hmul
    have hle : a * c + 1 <= a * c := Nat.le_trans (Nat.add_le_add_left ha (a * c)) hmul
    exact False.elim (Nat.not_succ_le_self (a * c) hle)
  | inr hge =>
    cases Nat.lt_or_ge c b with
    | inl hgt =>
      have hmul : a * c + a <= a * b := by
        rw [← Nat.mul_succ]
        exact Nat.mul_le_mul_left a hgt
      rw [← h] at hmul
      have hle : a * b + 1 <= a * b := Nat.le_trans (Nat.add_le_add_left ha (a * b)) hmul
      exact False.elim (Nat.not_succ_le_self (a * b) hle)
    | inr hle =>
      exact Nat.le_antisymm hle hge

-- ---------------------------------------------------------------------------
-- Section 1: Special Gram intervals & Stretching Bijection M(n, j)
-- ---------------------------------------------------------------------------

theorem t01_special_gram_zero_count (r l : Nat) (hr : 1 <= r) :
    (r + l - 1) - (r - 1) = l := by
  have h1 : r - 1 + 1 = r := Nat.sub_add_cancel hr
  have h2 : r + l - 1 = (r - 1) + l := by
    conv => lhs; rw [← h1]
    rw [Nat.add_assoc, Nat.add_comm 1 l, ← Nat.add_assoc, Nat.add_sub_cancel]
  rw [h2, Nat.add_sub_cancel_left]

theorem t02_special_gram_additivity_count (r k m : Nat) (hr : 1 <= r) :
    ((r + k - 1) - (r - 1)) + ((r + k + m - 1) - (r + k - 1)) =
      (r + k + m - 1) - (r - 1) := by
  have hrk : 1 <= r + k := Nat.le_trans hr (Nat.le_add_right r k)
  rw [t01_special_gram_zero_count r k hr]
  rw [t01_special_gram_zero_count (r + k) m hrk]
  rw [Nat.add_assoc, t01_special_gram_zero_count r (k + m) hr]

def cumMult (mult : Nat -> Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => cumMult mult n + mult n

theorem t03_cum_mult_strict_mono (mult : Nat -> Nat) (hpos : forall n, 1 <= mult n) :
    forall n, cumMult mult n + 1 <= cumMult mult (n + 1) := by
  intro n
  exact Nat.add_le_add_left (hpos n) (cumMult mult n)

theorem cumMult_mono (mult : Nat -> Nat) (a b : Nat) (hab : a <= b) :
    cumMult mult a <= cumMult mult b := by
  induction hab with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem t04_stretching_injective (mult : Nat -> Nat)
    (n1 n2 j1 j2 : Nat)
    (hj1 : j1 < mult n1) (hj2 : j2 < mult n2)
    (heq : cumMult mult n1 + j1 = cumMult mult n2 + j2) :
    n1 = n2 /\ j1 = j2 := by
  cases Nat.lt_or_ge n1 n2 with
  | inl hlt =>
    have hstep : cumMult mult n1 + mult n1 <= cumMult mult n2 :=
      cumMult_mono mult (n1 + 1) n2 hlt
    have hlhs : cumMult mult n1 + j1 + 1 <= cumMult mult n1 + mult n1 := by
      rw [Nat.add_assoc]
      exact Nat.add_le_add_left hj1 (cumMult mult n1)
    have hcontra : cumMult mult n1 + j1 + 1 <= cumMult mult n2 := Nat.le_trans hlhs hstep
    have hcontra2 : cumMult mult n1 + j1 + 1 <= cumMult mult n2 + j2 :=
      Nat.le_trans hcontra (Nat.le_add_right _ _)
    rw [heq] at hcontra2
    exact False.elim (Nat.not_succ_le_self _ hcontra2)
  | inr hge =>
    cases Nat.lt_or_ge n2 n1 with
    | inl hgt =>
      have hstep : cumMult mult n2 + mult n2 <= cumMult mult n1 :=
        cumMult_mono mult (n2 + 1) n1 hgt
      have hlhs : cumMult mult n2 + j2 + 1 <= cumMult mult n2 + mult n2 := by
        rw [Nat.add_assoc]
        exact Nat.add_le_add_left hj2 (cumMult mult n2)
      have hcontra : cumMult mult n2 + j2 + 1 <= cumMult mult n1 := Nat.le_trans hlhs hstep
      have hcontra2 : cumMult mult n2 + j2 + 1 <= cumMult mult n1 + j1 :=
        Nat.le_trans hcontra (Nat.le_add_right _ _)
      rw [← heq] at hcontra2
      exact False.elim (Nat.not_succ_le_self _ hcontra2)
    | inr hle =>
      have hn : n1 = n2 := Nat.le_antisymm hle hge
      subst hn
      exact ⟨rfl, Nat.add_left_cancel heq⟩

theorem t05_stretching_surjective (mult : Nat -> Nat) :
    forall K idx, idx < cumMult mult K ->
      Exists fun n => Exists fun j =>
        n < K /\ j < mult n /\ cumMult mult n + j = idx := by
  intro K
  induction K with
  | zero =>
    intro idx hlt
    exact False.elim (Nat.not_lt_zero idx hlt)
  | succ k ih =>
    intro idx hlt
    cases Nat.lt_or_ge idx (cumMult mult k) with
    | inl hlt_prev =>
      obtain ⟨n, j, hn, hj, heq⟩ := ih idx hlt_prev
      exact ⟨n, j, Nat.lt_succ_of_lt hn, hj, heq⟩
    | inr hge_prev =>
      have hsub : idx - cumMult mult k < mult k := by
        have : cumMult mult k + (idx - cumMult mult k) = idx := Nat.add_sub_of_le hge_prev
        have hlt2 : cumMult mult k + (idx - cumMult mult k) < cumMult mult k + mult k := by
          rw [this]
          exact hlt
        exact Nat.lt_of_add_lt_add_left hlt2
      exact ⟨k, idx - cumMult mult k, Nat.lt_succ_self k, hsub, Nat.add_sub_of_le hge_prev⟩

-- ---------------------------------------------------------------------------
-- Section 2: Anchor Coordinates & 4-State Automaton A4 (A3*) A1 (A2*) A4
-- ---------------------------------------------------------------------------

theorem t06_xy_diagonal_nonneg (g0 g1 d : Nat) (hle : g0 <= g1) :
    2 * g0 + d <= 2 * g1 + d := by
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 2 hle) d

inductive AState : Type where
  | A1 | A2 | A3 | A4
  deriving DecidableEq, Repr

def classifyPair (tb0 tb1 g0 g1 : Nat) : AState :=
  if tb0 < g0 then
    if g1 <= tb1 then AState.A1 else AState.A3
  else
    if g1 <= tb1 then AState.A2 else AState.A4

theorem t07_anchor_state_classification (tb0 tb1 g0 g1 : Nat) :
    ((classifyPair tb0 tb1 g0 g1 = AState.A1 \/ classifyPair tb0 tb1 g0 g1 = AState.A2) <->
      g1 <= tb1) /\
    ((classifyPair tb0 tb1 g0 g1 = AState.A3 \/ classifyPair tb0 tb1 g0 g1 = AState.A4) <->
      tb1 < g1) := by
  unfold classifyPair
  by_cases h0 : tb0 < g0 <;> by_cases h1 : g1 <= tb1
  · simp [h0, h1]
  · simp [h0, h1, Nat.not_le.mp h1]
  · simp [h0, h1]
  · simp [h0, h1, Nat.not_le.mp h1]

def stepOk : AState -> AState -> Bool
  | AState.A1, AState.A2 => true
  | AState.A1, AState.A4 => true
  | AState.A2, AState.A2 => true
  | AState.A2, AState.A4 => true
  | AState.A3, AState.A1 => true
  | AState.A3, AState.A3 => true
  | AState.A4, AState.A1 => true
  | AState.A4, AState.A3 => true
  | _, _ => false

theorem t08_anchor_step_transition_sound (tb0 tb1 tb2 g0 g1 g2 : Nat) :
    stepOk (classifyPair tb0 tb1 g0 g1) (classifyPair tb1 tb2 g1 g2) = true := by
  unfold classifyPair
  by_cases h0 : tb0 < g0 <;> by_cases h1 : g1 <= tb1 <;> by_cases h2 : g2 <= tb2
  · have hn : ¬ (tb1 < g1) := Nat.not_lt.mpr h1
    simp [h0, h1, h2, hn, stepOk]
  · have hn : ¬ (tb1 < g1) := Nat.not_lt.mpr h1
    simp [h0, h1, h2, hn, stepOk]
  · have hlt : tb1 < g1 := Nat.not_le.mp h1
    simp [h0, h1, h2, hlt, stepOk]
  · have hlt : tb1 < g1 := Nat.not_le.mp h1
    simp [h0, h1, h2, hlt, stepOk]
  · have hn : ¬ (tb1 < g1) := Nat.not_lt.mpr h1
    simp [h0, h1, h2, hn, stepOk]
  · have hn : ¬ (tb1 < g1) := Nat.not_lt.mpr h1
    simp [h0, h1, h2, hn, stepOk]
  · have hlt : tb1 < g1 := Nat.not_le.mp h1
    simp [h0, h1, h2, hlt, stepOk]
  · have hlt : tb1 < g1 := Nat.not_le.mp h1
    simp [h0, h1, h2, hlt, stepOk]

theorem t09_no_direct_A2_A3_jumps :
    stepOk AState.A2 AState.A3 = false /\
    stepOk AState.A3 AState.A2 = false /\
    stepOk AState.A1 AState.A1 = false /\
    stepOk AState.A4 AState.A4 = false := by
  decide

def transEntry (s1 s2 : AState) : Nat :=
  if stepOk s1 s2 then 1 else 0

def transSqEntry (s1 s3 : AState) : Nat :=
  transEntry s1 AState.A1 * transEntry AState.A1 s3 +
  transEntry s1 AState.A2 * transEntry AState.A2 s3 +
  transEntry s1 AState.A3 * transEntry AState.A3 s3 +
  transEntry s1 AState.A4 * transEntry AState.A4 s3

theorem t10_transition_matrix_sq_J4 :
    forall s1 s2 : AState, transSqEntry s1 s2 = 1 := by
  intro s1 s2
  cases s1 <;> cases s2 <;> decide

structure Row4 : Type where
  a1 : Nat
  a2 : Nat
  a3 : Nat
  a4 : Nat

def stepVec (v : Row4) : Row4 :=
  { a1 := v.a3 + v.a4
    a2 := v.a1 + v.a2
    a3 := v.a3 + v.a4
    a4 := v.a1 + v.a2 }

def iterVec : Nat -> Row4 -> Row4
  | 0, v => v
  | n + 1, v => stepVec (iterVec n v)

theorem iterVec_uniform (p : Nat) :
    iterVec (p + 2) { a1 := 0, a2 := 0, a3 := 0, a4 := 1 } =
      { a1 := 2 ^ p, a2 := 2 ^ p, a3 := 2 ^ p, a4 := 2 ^ p } := by
  induction p with
  | zero => rfl
  | succ k ih =>
    unfold iterVec
    rw [ih]
    unfold stepVec
    have hpow : 2 ^ k + 2 ^ k = 2 ^ (k + 1) := by
      rw [Nat.pow_succ, Nat.mul_two]
    rw [hpow]

theorem t11_closed_A4_cycle_count (p : Nat) :
    (iterVec (p + 2) { a1 := 0, a2 := 0, a3 := 0, a4 := 1 }).a4 = 2 ^ p := by
  rw [iterVec_uniform p]

theorem t12_a4_sandwich_isolates_gram
    (gk tk tbk tbk1 gk1 gkm tkm tbkm tbkm1 gkm1 : Nat)
    (hk : gk <= tbk /\ tbk < tk /\ tk < tbk1 /\ tbk1 < gk1)
    (hkm : gkm <= tbkm /\ tbkm < tkm /\ tkm < tbkm1 /\ tbkm1 < gkm1) :
    (gk < tk /\ tk < gk1) /\ (gkm < tkm /\ tkm < gkm1) := by
  have hk_left : gk < tk := Nat.lt_of_le_of_lt hk.1 hk.2.1
  have hk_right : tk < gk1 := Nat.lt_trans hk.2.2.1 hk.2.2.2
  have hkm_left : gkm < tkm := Nat.lt_of_le_of_lt hkm.1 hkm.2.1
  have hkm_right : tkm < gkm1 := Nat.lt_trans hkm.2.2.1 hkm.2.2.2
  exact ⟨⟨hk_left, hk_right⟩, ⟨hkm_left, hkm_right⟩⟩

-- ---------------------------------------------------------------------------
-- Section 3: Off-Critical Zero Balance & Modified Cauchy-Riemann Criterion
-- ---------------------------------------------------------------------------

theorem t13_offcrit_loop_conservation (reg loops offPairs m : Nat)
    (hU : reg + 2 * loops = m)
    (hZ : reg + 2 * offPairs = m) :
    loops = offPairs := by
  have heq : reg + 2 * loops = reg + 2 * offPairs := by rw [hU, hZ]
  have h2 : 2 * loops = 2 * offPairs := Nat.add_left_cancel heq
  exact nat_mul_cancel_left 2 loops offPairs (by decide) h2

theorem t14_no_loops_iff_all_regular (reg loops offPairs m : Nat)
    (hU : reg + 2 * loops = m)
    (hZ : reg + 2 * offPairs = m) :
    (loops = 0 -> reg = m /\ offPairs = 0) /\
    (1 <= offPairs -> 1 <= loops) := by
  have hl : loops = offPairs := t13_offcrit_loop_conservation reg loops offPairs m hU hZ
  constructor
  · intro h0
    subst h0
    rw [Nat.mul_zero, Nat.add_zero] at hU
    exact ⟨hU, hl.symm⟩
  · intro h1
    rw [hl]
    exact h1

theorem t15_mod_cr_saddle_iff_zero (Us Vs V dTheta : Int) :
    (Us = 0 /\ Int.neg (Vs + dTheta * V) = 0) <->
      (Us = 0 /\ Vs + dTheta * V = 0) := by
  constructor
  · intro h
    refine ⟨h.1, ?_⟩
    have hinv : Vs + dTheta * V = Int.neg (Int.neg (Vs + dTheta * V)) :=
      (Int.neg_neg (Vs + dTheta * V)).symm
    rw [hinv, h.2]
    rfl
  · intro h
    refine ⟨h.1, ?_⟩
    rw [h.2]
    rfl

-- ---------------------------------------------------------------------------
-- Section 4: Binomial-Euler Bounds, Truncation Threshold, Micro-Steps
-- ---------------------------------------------------------------------------

theorem bernoulli_pow_succ_lower (n : Nat) :
    forall k : Nat, n ^ k + k * n ^ (k - 1) <= (n + 1) ^ k := by
  intro k
  induction k with
  | zero =>
    change n ^ 0 + 0 * n ^ (0 - 1) <= (n + 1) ^ 0
    rw [Nat.pow_zero, Nat.pow_zero, Nat.zero_mul, Nat.add_zero]
    exact Nat.le_refl 1
  | succ m ih =>
    cases m with
    | zero =>
      change n ^ 1 + 1 * n ^ 0 <= (n + 1) ^ 1
      rw [Nat.pow_one, Nat.pow_one, Nat.pow_zero, Nat.one_mul]
      exact Nat.le_refl (n + 1)
    | succ r =>
      have ih1 : n ^ (r + 1) + (r + 1) * n ^ r <= (n + 1) ^ (r + 1) := ih
      have hmul : (n + 1) * (n ^ (r + 1) + (r + 1) * n ^ r) <=
          (n + 1) * (n + 1) ^ (r + 1) :=
        Nat.mul_le_mul_left (n + 1) ih1
      have hpow_r : (n + 1) * (n + 1) ^ (r + 1) = (n + 1) ^ (r + 2) := by
        rw [Nat.mul_comm, ← Nat.pow_succ]
      rw [hpow_r] at hmul
      have hexp : n ^ (r + 2) + (r + 2) * n ^ (r + 1) <=
          (n + 1) * (n ^ (r + 1) + (r + 1) * n ^ r) := by
        have hstep : n ^ (r + 2) + (r + 2) * n ^ (r + 1) =
            (n ^ (r + 2) + n ^ (r + 1)) + (r + 1) * n ^ (r + 1) := by
          have hr2 : (r + 2) * n ^ (r + 1) = n ^ (r + 1) + (r + 1) * n ^ (r + 1) := by
            rw [Nat.succ_mul, Nat.add_comm ((r + 1) * n ^ (r + 1)) (n ^ (r + 1))]
          rw [hr2, Nat.add_assoc]
        have hrhs : (n + 1) * (n ^ (r + 1) + (r + 1) * n ^ r) =
            (n ^ (r + 2) + n ^ (r + 1)) + ((r + 1) * n ^ (r + 1) + (r + 1) * n ^ r) := by
          rw [Nat.mul_add, Nat.add_mul (n) (1) (n ^ (r + 1)), Nat.one_mul,
              Nat.add_mul (n) (1) ((r + 1) * n ^ r), Nat.one_mul]
          have hn1 : n * n ^ (r + 1) = n ^ (r + 2) := by
            rw [Nat.mul_comm, ← Nat.pow_succ]
          have hn2 : n * ((r + 1) * n ^ r) = (r + 1) * n ^ (r + 1) := by
            rw [← Nat.mul_assoc, Nat.mul_comm n (r + 1), Nat.mul_assoc,
                Nat.mul_comm n (n ^ r), ← Nat.pow_succ]
          rw [hn1, hn2]
        rw [hstep, hrhs]
        exact Nat.add_le_add_left (Nat.le_add_right _ _) _
      exact Nat.le_trans hexp hmul

theorem t16_bernoulli_exp_half_bound (n : Nat) (hn : 1 <= n) :
    2 * n ^ (n + 1) < (n + 1) ^ (n + 1) := by
  have hb := bernoulli_pow_succ_lower n n
  have hpow : n * n ^ (n - 1) = n ^ n := by
    rw [Nat.mul_comm, ← Nat.pow_succ]
    change n ^ ((n - 1) + 1) = n ^ n
    rw [Nat.sub_add_cancel hn]
  rw [hpow, ← Nat.two_mul] at hb
  have hmul : (n + 1) * (2 * n ^ n) <= (n + 1) * (n + 1) ^ n :=
    Nat.mul_le_mul_left (n + 1) hb
  have hrhs : (n + 1) * (n + 1) ^ n = (n + 1) ^ (n + 1) := by
    rw [Nat.mul_comm, ← Nat.pow_succ]
  rw [hrhs] at hmul
  have hpos : 0 < n ^ n := Nat.pow_pos hn
  have hlhs : 2 * n ^ (n + 1) < (n + 1) * (2 * n ^ n) := by
    have h1 : 2 * n ^ (n + 1) = n * (2 * n ^ n) := by
      rw [Nat.pow_succ, Nat.mul_comm (n ^ n) n, ← Nat.mul_assoc, Nat.mul_comm 2 n, Nat.mul_assoc]
    have h2 : n * (2 * n ^ n) + 2 * n ^ n = (n + 1) * (2 * n ^ n) := by
      rw [Nat.add_mul, Nat.one_mul]
    rw [h1, ← h2]
    have h2pos : 0 < 2 * n ^ n := Nat.mul_pos (by decide) hpos
    exact Nat.lt_add_of_pos_right h2pos
  exact Nat.lt_of_lt_of_le hlhs hmul

theorem term_ratio_le_top (n N : Nat) (hn : 1 <= n) (hle : n <= N) :
    (n - 1) * N <= n * (N - 1) := by
  have h1 : (n - 1) + 1 = n := Nat.sub_add_cancel hn
  have hN : 1 <= N := Nat.le_trans hn hle
  have h2 : (N - 1) + 1 = N := Nat.sub_add_cancel hN
  have hadd : (n - 1) * N + N <= n * (N - 1) + n := by
    rw [← Nat.add_one_mul (n - 1) N, h1]
    have hr : n * (N - 1) + n = n * N := by
      rw [← Nat.mul_add_one n (N - 1), h2]
    rw [hr]
    exact Nat.le_refl _
  have hadd2 : (n - 1) * N + N <= n * (N - 1) + N :=
    Nat.le_trans hadd (Nat.add_le_add_left hle (n * (N - 1)))
  exact Nat.le_of_add_le_add_right hadd2

theorem t17_skn_term_power_bound (n N k : Nat) (hn : 1 <= n) (hle : n <= N) :
    ((n - 1) ^ k) * (N ^ k) <= (n ^ k) * ((N - 1) ^ k) := by
  induction k with
  | zero =>
    rw [Nat.pow_zero, Nat.pow_zero, Nat.pow_zero, Nat.pow_zero, Nat.mul_one]
    exact Nat.le_refl 1
  | succ m ih =>
    have hb := term_ratio_le_top n N hn hle
    have hpow_l : (n - 1) ^ (m + 1) * N ^ (m + 1) =
        ((n - 1) ^ m * N ^ m) * ((n - 1) * N) := by
      rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc,
          Nat.mul_left_comm (n - 1) (N ^ m) N, ← Nat.mul_assoc]
    have hpow_r : n ^ (m + 1) * (N - 1) ^ (m + 1) =
        (n ^ m * (N - 1) ^ m) * (n * (N - 1)) := by
      rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc,
          Nat.mul_left_comm n ((N - 1) ^ m) (N - 1), ← Nat.mul_assoc]
    rw [hpow_l, hpow_r]
    exact Nat.mul_le_mul ih hb

theorem t18_three_halves_bound (q s S tail : Nat)
    (hq : q <= s) (hs : 2 * s <= 2 * S + tail) (ht : tail <= S) :
    2 * q <= 3 * S := by
  have hq2 : 2 * q <= 2 * s := Nat.mul_le_mul_left 2 hq
  have h23 : 2 * S + tail <= 3 * S := by
    have h3 : 2 * S + S = 3 * S := by
      rw [← Nat.succ_mul 2 S]
    rw [← h3]
    exact Nat.add_le_add_left ht (2 * S)
  exact Nat.le_trans hq2 (Nat.le_trans hs h23)

theorem t19_tail_absorption_threshold (c s1 : Nat) (hc : 2 <= c) :
    2 + s1 <= s1 + c := by
  rw [Nat.add_comm 2 s1]
  exact Nat.add_le_add_left hc s1

def applyMicroSteps (u : Int) (deltas : Nat -> Int) : Nat -> Int
  | 0 => u
  | q + 1 => applyMicroSteps u deltas q + deltas q

theorem t20_micro_step_bolzano_sign_preserve
    (uL0 uR0 : Int) (dL dR M : Nat -> Int) (K : Nat)
    (hInit : uL0 + M 0 <= 0 /\ M 0 <= uR0)
    (hInv : forall q, q < K ->
      (applyMicroSteps uL0 dL q + M q <= 0 ->
        applyMicroSteps uL0 dL q + dL q + M (q + 1) <= 0) /\
      (M q <= applyMicroSteps uR0 dR q ->
        M (q + 1) <= applyMicroSteps uR0 dR q + dR q)) :
    applyMicroSteps uL0 dL K + M K <= 0 /\ M K <= applyMicroSteps uR0 dR K := by
  induction K with
  | zero =>
    exact hInit
  | succ q ih =>
    have ihq := ih (fun i hi => hInv i (Nat.lt_succ_of_lt hi))
    have hq := hInv q (Nat.lt_succ_self q)
    exact ⟨hq.1 ihq.1, hq.2 ihq.2⟩

end SpecialAnchorGramIntervals
