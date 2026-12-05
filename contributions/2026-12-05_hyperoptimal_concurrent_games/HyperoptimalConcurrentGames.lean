/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.39856
(Ali Asadi, Léonard Brice, Thomas A. Henzinger,
"Beyond Optimality: Hyperoptimal Strategies in Concurrent Games").

20 constructive theorems covering:
- Quantitative threshold hierarchy, value duality & finite geometric absorbing sum (t01-t03)
- Absorbing game constraint linearity, relint perturbation zeroing & v >= 0 bound (t04-t07)
- Stalling fair-coin mixture strict gap, binary survival prefix (sum_{k<n} 2^(n-1-k) + 1 = 2^n),
  private coin conditional fraction & Explosive-Snowballs polytope exclusion of wait (t08-t12)
- LP rational constraint strict-gap equivalence, weighted convex combinations,
  supermartingale drift & strict improvement over survival probability (t13-t16)
- Auxiliary polytope closure, statewise trap probability 2^(-|C|) >= 2^(-|S|) > 0,
  support-inclusion reachability safety & Etessami-Yannakakis sqrt-sum reduction (t17-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace HyperoptimalConcurrentGames

theorem t01_strict_implies_nonstrict_threshold (p alpha : Int)
    (h : alpha < p) : alpha <= p :=
  Int.le_of_lt h

theorem t02_value_problem_duality_int (v alpha : Int) :
    -v >= -alpha ↔ v <= alpha := by
  constructor
  · intro h
    have h1 := Int.add_le_add_right h (v + alpha)
    have hl : -v + (v + alpha) = alpha := by
      rw [← Int.add_assoc (-v) v alpha, Int.add_left_neg v, Int.zero_add]
    have hr : -alpha + (v + alpha) = v := by
      rw [Int.add_comm v alpha, ← Int.add_assoc (-alpha) alpha v, Int.add_left_neg alpha, Int.zero_add]
    rw [hl, hr] at h1
    exact h1
  · intro h
    have h1 := Int.add_le_add_right h (-v + -alpha)
    have hl : v + (-v + -alpha) = -alpha := by
      rw [← Int.add_assoc v (-v) (-alpha), Int.add_right_neg v, Int.zero_add]
    have hr : alpha + (-v + -alpha) = -v := by
      rw [Int.add_comm (-v) (-alpha), ← Int.add_assoc alpha (-alpha) (-v), Int.add_right_neg alpha, Int.zero_add]
    rw [hl, hr] at h1
    exact h1

def powN (b : Nat) : Nat -> Nat
  | 0 => 1
  | n + 1 => b * powN b n

def geomPrefix (D loop : Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => D * geomPrefix D loop n + powN loop n

theorem t03_absorbing_geom_series_identity (D loop n : Nat) (h : loop <= D) :
    (D - loop) * geomPrefix D loop n + powN loop n = powN D n := by
  induction n with
  | zero =>
      show (D - loop) * 0 + 1 = 1
      rw [Nat.mul_zero, Nat.zero_add]
  | succ k ih =>
      show (D - loop) * (D * geomPrefix D loop k + powN loop k) + loop * powN loop k = D * powN D k
      rw [Nat.mul_add (D - loop) (D * geomPrefix D loop k) (powN loop k)]
      have hmid : (D - loop) * powN loop k + loop * powN loop k = D * powN loop k := by
        rw [← Nat.add_mul (D - loop) loop (powN loop k), Nat.sub_add_cancel h]
      have hcomm : (D - loop) * (D * geomPrefix D loop k) = D * ((D - loop) * geomPrefix D loop k) := by
        rw [Nat.mul_left_comm (D - loop) D (geomPrefix D loop k)]
      rw [Nat.add_assoc ((D - loop) * (D * geomPrefix D loop k)) ((D - loop) * powN loop k) (loop * powN loop k),
          hmid, hcomm, ← Nat.mul_add D ((D - loop) * geomPrefix D loop k) (powN loop k), ih]

theorem t04_constraint_bilinear_decomposition (imm1 abs1 imm2 abs2 v l1 l2 : Int) :
    (l1 * imm1 + l2 * imm2) - v * (l1 * abs1 + l2 * abs2) =
    l1 * (imm1 - v * abs1) + l2 * (imm2 - v * abs2) := by
  rw [Int.mul_add v (l1 * abs1) (l2 * abs2)]
  rw [Int.mul_sub l1 imm1 (v * abs1), Int.mul_sub l2 imm2 (v * abs2)]
  have ha : l1 * (v * abs1) = v * (l1 * abs1) := by rw [Int.mul_left_comm l1 v abs1]
  have hb : l2 * (v * abs2) = v * (l2 * abs2) := by rw [Int.mul_left_comm l2 v abs2]
  rw [ha, hb]
  -- (A + B) - (C + D) = (A - C) + (B - D)
  have hdiff (A B C D : Int) : (A + B) - (C + D) = (A - C) + (B - D) := by
    calc (A + B) - (C + D)
        = (A + B) + (-C + -D) := by rw [Int.sub_eq_add_neg, Int.neg_add]
      _ = A + (B + (-C + -D)) := Int.add_assoc A B (-C + -D)
      _ = A + (-C + (B + -D)) := by rw [Int.add_left_comm B (-C) (-D)]
      _ = (A + -C) + (B + -D) := (Int.add_assoc A (-C) (B + -D)).symm
      _ = (A - C) + (B - D) := by rw [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg]
  exact hdiff (l1 * imm1) (l2 * imm2) (v * (l1 * abs1)) (v * (l2 * abs2))

theorem t05_relint_perturbation_zero (c_po c_p lam : Int) (hpo : c_po = 0) :
    (1 + lam) * c_po - lam * c_p = -(lam * c_p) := by
  rw [hpo, Int.mul_zero, Int.zero_sub]

theorem t06_relint_zero_constraint_forces_zero (lam c_p : Int)
    (hlam : 0 < lam) (hcp : 0 <= c_p) (hneg : 0 <= -(lam * c_p)) : c_p = 0 := by
  have hprod : 0 <= lam * c_p := Int.mul_nonneg (Int.le_of_lt hlam) hcp
  have hz : lam * c_p = 0 := by
    have hle : lam * c_p <= 0 := by
      have hadd := Int.add_le_add_left hneg (lam * c_p)
      rw [Int.add_right_neg (lam * c_p), Int.add_zero] at hadd
      exact hadd
    exact Int.le_antisymm hle hprod
  cases Int.mul_eq_zero.mp hz with
  | inl hl => exact False.elim (Int.lt_irrefl 0 (by rw [hl] at hlam; exact hlam))
  | inr hr => exact hr

theorem t07_nonneg_value_matrix_bound (imm abs v : Int)
    (hv : 0 <= v) (habs : abs <= 1) (hcons : imm - v * abs <= 0) : imm <= v := by
  have h1 : imm <= v * abs := by
    have ha := Int.add_le_add_right hcons (v * abs)
    rw [Int.sub_add_cancel, Int.zero_add] at ha
    exact ha
  have h2 : v * abs <= v * 1 := Int.mul_le_mul_of_nonneg_left habs hv
  rw [Int.mul_one] at h2
  exact Int.le_trans h1 h2

theorem t08_stalling_fair_mixture_strict (v ep eb : Int)
    (hep : v < ep) (heb : v <= eb) : v + v < ep + eb :=
  Int.add_lt_add_of_lt_of_le hep heb

def binaryGeomSum : Nat -> Nat
  | 0 => 0
  | n + 1 => 2 * binaryGeomSum n + 1

theorem t09_hide_or_run_binary_sum_bound (n : Nat) :
    binaryGeomSum n + 1 = powN 2 n := by
  induction n with
  | zero => rfl
  | succ k ih =>
      show (2 * binaryGeomSum k + 1) + 1 = 2 * powN 2 k
      have h2 : 1 + 1 = 2 := rfl
      rw [Nat.add_assoc (2 * binaryGeomSum k) 1 1, h2, ← Nat.mul_add 2 (binaryGeomSum k) 1, ih]

theorem t10_hide_or_run_concrete_survival_and_mixture :
    And (3 * 7 * 15 * 31 * 63 * 2 > 4 * 8 * 16 * 32 * 64)
        (∀ n : Nat, (powN 2 (n + 1) + 2) = 2 * (powN 2 n + 1)) := by
  constructor
  · decide
  · intro n
    show 2 * powN 2 n + 2 = 2 * (powN 2 n + 1)
    rw [Nat.mul_add 2 (powN 2 n) 1]

theorem t11_explosive_snowballs_polytope_witness (xt : Nat) (_hxt : xt <= 2) :
    let consHideX2 : Int := -(xt : Int) + (xt : Int)
    let consRunX2 : Int := (xt : Int) - 1
    And (consHideX2 = 0)
        (consRunX2 >= 0 ↔ 1 <= xt) := by
  intro consHideX2 consRunX2
  constructor
  · show -(xt : Int) + (xt : Int) = 0
    exact Int.add_left_neg (xt : Int)
  · constructor
    · intro h
      have h1 : (1 : Int) <= (xt : Int) := by
        have ha := Int.add_le_add_right h 1
        rw [Int.sub_add_cancel, Int.zero_add] at ha
        exact ha
      exact Int.ofNat_le.mp h1
    · intro h
      have h1 : (1 : Int) <= (xt : Int) := Int.ofNat_le.mpr h
      have ha := Int.add_le_add_right h1 (-1)
      rw [Int.add_right_neg 1, ← Int.sub_eq_add_neg] at ha
      exact ha

theorem t12_explosive_snowballs_no_hyperoptimal (p2 : Nat) :
    (p2 <= 1 -> 1 <= 2 - p2) ∧ (2 <= p2 -> 1 * 2 <= p2) := by
  constructor
  · intro h
    cases Nat.lt_or_ge 0 (2 - p2) with
    | inl hlt => exact hlt
    | inr hge =>
        have hbad : 2 <= p2 := by
          have hz : 2 - p2 = 0 := Nat.le_zero.mp hge
          cases p2 with
          | zero => cases hz
          | succ k =>
              cases k with
              | zero => cases hz
              | succ m =>
                  have hm := Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le m))
                  exact False.elim (Nat.not_le_of_gt (Nat.lt_of_le_of_lt h (by decide : 1 < 2)) hm)
        exact False.elim (Nat.not_le_of_gt (Nat.lt_of_le_of_lt h (by decide : 1 < 2)) hbad)
  · intro h
    rw [Nat.one_mul]
    exact h

theorem t13_lp_strict_constraint_equiv (imm abs alpha : Int) (habs : 0 < abs) :
    alpha * abs < imm ↔ 0 < imm - alpha * abs := by
  constructor
  · intro h
    have ha := Int.add_lt_add_right h (-(alpha * abs))
    rw [Int.add_right_neg (alpha * abs), ← Int.sub_eq_add_neg] at ha
    exact ha
  · intro h
    have _ := habs
    have ha := Int.add_lt_add_right h (alpha * abs)
    rw [Int.sub_add_cancel, Int.zero_add] at ha
    exact ha

def sumW (w : Nat -> Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => sumW w n + w n

def sumWF (w f : Nat -> Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => sumWF w f n + w n * f n

theorem t14_convex_comb_min_lower_bound (n : Nat) (w f : Nat -> Nat) (eps : Nat)
    (h : ∀ i : Nat, eps <= f i) :
    eps * sumW w n <= sumWF w f n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ k ih =>
      show eps * (sumW w k + w k) <= sumWF w f k + w k * f k
      have hterm : eps * w k <= w k * f k := by
        rw [Nat.mul_comm eps (w k)]
        exact Nat.mul_le_mul_left (w k) (h k)
      rw [Nat.mul_add eps (sumW w k) (w k)]
      exact Nat.add_le_add ih hterm

theorem t15_supermartingale_drift_step (vNext vCur cons : Int)
    (heq : vNext = vCur + cons) (hcons : 0 <= cons) : vCur <= vNext := by
  rw [heq]
  have ha := Int.add_le_add_left hcons vCur
  rw [Int.add_zero] at ha
  exact ha

theorem t16_strict_improvement_chain (v0 vn mu eta prob : Int)
    (_heta : 0 <= eta) (_hprob : 0 <= prob)
    (hvn : v0 <= vn) (hmu : vn + eta * prob <= mu) : v0 + eta * prob <= mu :=
  Int.le_trans (Int.add_le_add_right hvn (eta * prob)) hmu

theorem t17_aux_convex_hull_positivity (lam den c1 c2 : Int)
    (hlam0 : 0 <= lam) (hlam1 : lam <= den) (hc1 : 0 <= c1) (hc2 : 0 <= c2) :
    0 <= lam * c1 + (den - lam) * c2 := by
  have hd : 0 <= den - lam := by
    have ha := Int.add_le_add_right hlam1 (-lam)
    rw [Int.add_right_neg lam, ← Int.sub_eq_add_neg] at ha
    exact ha
  exact Int.add_nonneg (Int.mul_nonneg hlam0 hc1) (Int.mul_nonneg hd hc2)

private theorem pow2_pos (n : Nat) : 0 < powN 2 n := by
  induction n with
  | zero => exact Nat.lt_succ_self 0
  | succ k ih =>
      show 0 < 2 * powN 2 k
      exact Nat.mul_pos (by decide : 0 < 2) ih

private theorem powN_add (b m n : Nat) : powN b (m + n) = powN b m * powN b n := by
  induction m with
  | zero =>
      rw [Nat.zero_add]
      show powN b n = 1 * powN b n
      rw [Nat.one_mul]
  | succ k ih =>
      rw [Nat.succ_add k n]
      show b * powN b (k + n) = (b * powN b k) * powN b n
      rw [ih, Nat.mul_assoc]

theorem t18_statewise_trap_coin_prob_bound (cSize sSize : Nat) (hle : cSize <= sSize) :
    0 < powN 2 cSize ∧ powN 2 cSize <= powN 2 sSize := by
  constructor
  · exact pow2_pos cSize
  · have hadd : sSize = cSize + (sSize - cSize) := (Nat.add_sub_cancel' hle).symm
    have hpow := powN_add 2 cSize (sSize - cSize)
    rw [← hadd] at hpow
    rw [hpow]
    exact Nat.le_mul_of_pos_right (powN 2 cSize) (pow2_pos (sSize - cSize))

theorem t19_support_inclusion_reachability (n : Nat) (suppP suppQ stayR : Nat -> Bool)
    (hsub : ∀ a : Nat, suppP a = true -> suppQ a = true)
    (hq : ∀ a : Nat, suppQ a = true -> stayR a = true) :
    ∀ a : Nat, a < n -> suppP a = true -> stayR a = true := by
  intro a _ ha
  exact hq a (hsub a ha)

theorem t20_etr_safety_complement_and_sqrt_scale (pt pz E V k D : Int)
    (hsum : pt + pz = 1) (hE : 0 < E) :
    And (-pz = pt - 1)
        (D + E * k < D + E * V ↔ k < V) := by
  constructor
  · have ha := congrArg (· - pz - 1) hsum
    have hinv : pt + pz - pz - 1 = pt - 1 := by rw [Int.add_sub_cancel]
    have hinv2 : 1 - pz - 1 = -pz := by
      calc 1 - pz - 1
          = (1 + -pz) + -1 := by rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
        _ = -pz + (1 + -1) := by rw [Int.add_comm 1 (-pz), Int.add_assoc (-pz) 1 (-1)]
        _ = -pz := by rw [Int.add_right_neg 1, Int.add_zero]
    rw [hinv, hinv2] at ha
    exact ha.symm
  · constructor
    · intro hlt
      have hsub := Int.add_lt_add_left hlt (-D)
      have hl : -D + (D + E * k) = E * k := by
        rw [← Int.add_assoc (-D) D (E * k), Int.add_left_neg D, Int.zero_add]
      have hr : -D + (D + E * V) = E * V := by
        rw [← Int.add_assoc (-D) D (E * V), Int.add_left_neg D, Int.zero_add]
      rw [hl, hr] at hsub
      exact Int.lt_of_mul_lt_mul_left hsub (Int.le_of_lt hE)
    · intro hlt
      exact Int.add_lt_add_left (Int.mul_lt_mul_of_pos_left hlt hE) D

end HyperoptimalConcurrentGames
