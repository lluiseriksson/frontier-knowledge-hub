/- Cycle #487: arXiv:2610.38847 (David Ponarovsky)
   Local Quantum Fault Tolerance Without Expansion
   20 constructive zero-axiom Lean 4.36.0 theorems. -/

namespace LocalQuantumFtToric

theorem t01_dimension_requirement (d dp : Nat) (h1 : 2 ≤ dp) (h2 : 2 ≤ d - dp) :
    4 ≤ d := by
  have hle : dp + 2 ≤ d := by
    cases Nat.lt_or_ge d dp with
    | inl hlt =>
      have hz : d - dp = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt hlt)
      rw [hz] at h2
      exact absurd h2 (by decide)
    | inr hge =>
      have : dp + (d - dp) = d := Nat.add_sub_of_le hge
      rw [← this]
      exact Nat.add_le_add_left h2 dp
  exact Nat.le_trans (Nat.add_le_add_right h1 2) hle

theorem t02_toric_4_2_combinatorics :
    4 * (4 - 1) / 2 = 6 ∧ 2 ^ 4 = 16 ∧ 80 * (4 + 1) ^ 2 = 2000 := by
  decide

theorem t03_cube_root_potential_strict_drop (sumU sumV : Nat) (hshift : sumU + 1 ≤ sumV) :
    sumU < sumV :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self sumU) hshift

theorem t04_base_dprime2_even_boundary (k c b : Nat) (hcancel : b + 2 * c = 2 * k) :
    b % 2 = 0 := by
  have h1 : (b + 2 * c) % 2 = b % 2 := by
    rw [Nat.add_mul_mod_self_left]
  rw [← h1, hcancel, Nat.mul_mod_right]

theorem t05_recursive_support_strict_drop (k : Nat) (hk : 1 ≤ k) : k - 1 < k :=
  Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 1) hk) (by decide)

theorem t06_potwall_edge_pole_nonincrease (lv lu mg : Nat)
    (hle : lv ≤ mg) (hmax : lv = mg → lu = lv) (hlt : lv < mg → lu ≤ lv + 1) :
    lu ≤ mg := by
  cases Nat.eq_or_lt_of_le hle with
  | inl heq =>
    rw [hmax heq, heq]
    exact Nat.le_refl mg
  | inr hstrict =>
    exact Nat.le_trans (hlt hstrict) hstrict

theorem t07_potwall_size_strict_decrease (sBefore sAfter pBefore pAfter : Nat)
    (hs : sAfter ≤ sBefore) (hp : pAfter + 1 ≤ pBefore) :
    (sAfter + pAfter) + 1 ≤ sBefore + pBefore := by
  have h1 : (sAfter + pAfter) + 1 = sAfter + (pAfter + 1) := by ac_rfl
  rw [h1]
  exact Nat.add_le_add hs hp

theorem t08_dual_toric_symmetry (d dp : Nat) (hdp : 2 ≤ dp) (hdual : 2 ≤ d - dp) :
    2 ≤ d - dp ∧ 2 ≤ d - (d - dp) := by
  refine ⟨hdual, ?_⟩
  have hle : dp ≤ d := by
    cases Nat.lt_or_ge d dp with
    | inl hlt =>
      have hz : d - dp = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt hlt)
      rw [hz] at hdual
      exact absurd hdual (by decide)
    | inr hge => exact hge
  have heq : d - (d - dp) = dp := Nat.sub_sub_self hle
  rwa [heq]

theorem t09_explanation_alpha_beta_identity (d : Nat) :
    40 * (d + 1) * (d + 1) = 8 * (d + 1) * (5 * (d + 1)) := by
  have h40 : (40 : Nat) = 8 * 5 := rfl
  rw [h40]
  calc
    8 * 5 * (d + 1) * (d + 1) = 8 * (d + 1) * (5 * (d + 1)) := by ac_rfl

theorem t10_explanation_step_margin_r0 (d : Nat) :
    4 * (d + 1) + (d + 1) = 5 * (d + 1) := by
  have h5 : (5 : Nat) = 4 + 1 := rfl
  rw [h5, Nat.add_mul, Nat.one_mul]

theorem t11_explanation_chi_recurrence (d r : Nat) (hr : r ≤ 2) :
    (40 * (d + 1) ^ 2 - (r + 1) * (d + 1)) + (d + 1) = 40 * (d + 1) ^ 2 - r * (d + 1) := by
  have hle : (r + 1) * (d + 1) ≤ 40 * (d + 1) ^ 2 := by
    have h40 : r + 1 ≤ 40 * (d + 1) := by
      have h3 : r + 1 ≤ 3 := Nat.succ_le_succ hr
      have h40le : 3 ≤ 40 * (d + 1) := by
        calc 3 ≤ 40 * 1 := by decide
        _ ≤ 40 * (d + 1) := Nat.mul_le_mul_left 40 (Nat.succ_le_succ (Nat.zero_le d))
      exact Nat.le_trans h3 h40le
    calc
      (r + 1) * (d + 1) ≤ (40 * (d + 1)) * (d + 1) := Nat.mul_le_mul_right (d + 1) h40
      _ = 40 * ((d + 1) * (d + 1)) := Nat.mul_assoc 40 (d + 1) (d + 1)
      _ = 40 * (d + 1) ^ 2 := by rw [← Nat.pow_two (d + 1)]
  rw [← Nat.sub_add_comm hle]
  have hplus : (r + 1) * (d + 1) = r * (d + 1) + (d + 1) := by
    rw [Nat.add_mul, Nat.one_mul]
  have hsub2 : 40 * (d + 1) ^ 2 + (d + 1) - (r * (d + 1) + (d + 1)) =
      40 * (d + 1) ^ 2 - r * (d + 1) := Nat.add_sub_add_right _ (d + 1) _
  rwa [← hplus] at hsub2

theorem t12_explanation_branch_margin (d : Nat) :
    2 * d * (5 * (d + 1)) < 40 * (d + 1) ^ 2 - 3 * (d + 1) := by
  have h40sq : 40 * (d + 1) ^ 2 - 3 * (d + 1) = (40 * d + 37) * (d + 1) := by
    rw [Nat.pow_two, ← Nat.mul_assoc 40 (d + 1) (d + 1)]
    have hex : 40 * (d + 1) = (40 * d + 37) + 3 := by
      rw [Nat.mul_add, Nat.mul_one]
    rw [hex, Nat.add_mul, Nat.add_sub_cancel]
  have hlhs : 2 * d * (5 * (d + 1)) = (10 * d) * (d + 1) := by
    have h10 : (10 : Nat) = 2 * 5 := rfl
    rw [h10]
    ac_rfl
  rw [h40sq, hlhs]
  have hcoef : 10 * d < 40 * d + 37 := by
    have h40d : 40 * d = 10 * d + 30 * d := by
      have : (40 : Nat) = 10 + 30 := rfl
      rw [this, Nat.add_mul]
    rw [h40d]
    have hpos : 0 < 30 * d + 37 := by
      rw [Nat.add_comm]
      exact Nat.lt_of_lt_of_le (by decide : 0 < 37) (Nat.le_add_right 37 (30 * d))
    have hx : 10 * d + (30 * d + 37) = 10 * d + 30 * d + 37 := (Nat.add_assoc _ _ _).symm
    rw [← hx]
    exact Nat.lt_add_of_pos_right hpos
  exact Nat.mul_lt_mul_of_pos_right hcoef (Nat.succ_pos d)

theorem t13_explanation_monotone_X (d r : Nat) (hr : r ≤ 3) :
    40 * (d + 1) ^ 2 - 3 * (d + 1) ≤ 40 * (d + 1) ^ 2 - r * (d + 1) :=
  Nat.sub_le_sub_left (Nat.mul_le_mul_right (d + 1) hr) _

theorem t14_explanation_final_layer_margin (d : Nat) :
    (d + 1) + 2 * d * (5 * (d + 1)) ≤ 40 * (d + 1) ^ 2 + (40 * (d + 1) ^ 2 - 3 * (d + 1)) := by
  have h1 : d + 1 ≤ 40 * (d + 1) ^ 2 := by
    have h1le : 1 ≤ 40 * (d + 1) := by
      calc 1 ≤ 40 * 1 := by decide
      _ ≤ 40 * (d + 1) := Nat.mul_le_mul_left 40 (Nat.succ_pos d)
    calc
      d + 1 = 1 * (d + 1) := (Nat.one_mul _).symm
      _ ≤ (40 * (d + 1)) * (d + 1) := Nat.mul_le_mul_right (d + 1) h1le
      _ = 40 * (d + 1) ^ 2 := by rw [Nat.mul_assoc, Nat.pow_two]
  exact Nat.add_le_add h1 (Nat.le_of_lt (t12_explanation_branch_margin d))

theorem t15_explanation_arrow_and_fork_bounds (alpha beta A s F m : Nat)
    (hs : beta * s ≤ alpha * (m + 1)) (ha : A ≤ alpha * (m + 1) - beta * s)
    (hf : F ≤ m - 1) (hm : 1 ≤ m) :
    A + beta * s ≤ alpha * (m + 1) ∧ F + 1 ≤ m := by
  constructor
  · exact (Nat.sub_add_cancel hs) ▸ Nat.add_le_add_right ha (beta * s)
  · have : F + 1 ≤ (m - 1) + 1 := Nat.add_le_add_right hf 1
    rwa [Nat.sub_add_cancel hm] at this

theorem t16_edge_to_leaf_ratio_bound (alpha A F m : Nat)
    (halpha : 1 ≤ alpha) (hm : 1 ≤ m)
    (ha : A ≤ alpha * (m + 1)) (hf : F ≤ m - 1) :
    A + F ≤ 2 * alpha * m := by
  have hsum : A + F ≤ alpha * (m + 1) + (m - 1) := Nat.add_le_add ha hf
  have hsplit : alpha * (m + 1) + (m - 1) = alpha * m + ((m - 1) + alpha) := by
    rw [Nat.mul_add, Nat.mul_one]
    ac_rfl
  have hm_tail : (m - 1) + alpha ≤ alpha * m := by
    have hs : m = (m - 1) + 1 := (Nat.sub_add_cancel hm).symm
    generalize m - 1 = k at hs
    subst hs
    rw [Nat.mul_add, Nat.mul_one]
    have hk : k ≤ alpha * k := by
      calc k = 1 * k := (Nat.one_mul k).symm
      _ ≤ alpha * k := Nat.mul_le_mul_right k halpha
    exact Nat.add_le_add_right hk alpha
  have h2a : alpha * m + alpha * m = 2 * alpha * m := by
    rw [← Nat.two_mul (alpha * m), Nat.mul_assoc]
  exact Nat.le_trans hsum (hsplit ▸ h2a ▸ Nat.add_le_add_left hm_tail (alpha * m))

theorem t17_tree_separator_split_bound (tau tau1 tau2 m m1 m2 : Nat)
    (ht : tau1 + tau2 = tau) (hm : m1 + m2 = m) :
    tau1 * m ≤ tau * m1 ∨ tau2 * m ≤ tau * m2 := by
  cases Nat.lt_or_ge (tau * m1) (tau1 * m) with
  | inr hle => exact Or.inl hle
  | inl hgt1 =>
    cases Nat.lt_or_ge (tau * m2) (tau2 * m) with
    | inr hle2 => exact Or.inr hle2
    | inl hgt2 =>
      have hadd : tau * m1 + tau * m2 < tau1 * m + tau2 * m := Nat.add_lt_add hgt1 hgt2
      rw [← Nat.mul_add, ← Nat.add_mul, ht, hm, Nat.mul_comm] at hadd
      exact absurd hadd (Nat.lt_irrefl _)

theorem t18_cyclic_walk_leaf_pigeonhole (m l b tau gamma : Nat)
    (_hgamma : 1 ≤ gamma) (hratio : tau ≤ gamma * m) (hb : b ≤ 2 * (l + 1)) :
    b * tau ≤ m * (l + 1) * (2 * gamma) := by
  have h1 : b * tau ≤ (2 * (l + 1)) * (gamma * m) := Nat.mul_le_mul hb hratio
  have h2 : (2 * (l + 1)) * (gamma * m) = m * (l + 1) * (2 * gamma) := by ac_rfl
  exact h2 ▸ h1

theorem t19_subtree_unique_modulus_projection (a b n : Nat)
    (hab : a < b) (hdiff : b - a < n) :
    ¬ (n ∣ (b - a)) := by
  intro hdvd
  have hpos : 0 < b - a := Nat.sub_pos_of_lt hab
  have hle : n ≤ b - a := Nat.le_of_dvd hpos hdvd
  exact absurd hle (Nat.not_le_of_gt hdiff)

theorem t20_prob_exponent_factorization (d : Nat) :
    2 ^ (d + 2) * (4 * d) = 2 ^ (d + 4) * d := by
  calc
    2 ^ (d + 2) * (4 * d) = (2 ^ (d + 2) * 4) * d := (Nat.mul_assoc _ 4 d).symm
    _ = (2 ^ (d + 2) * 2 ^ 2) * d := rfl
    _ = 2 ^ ((d + 2) + 2) * d := by rw [(Nat.pow_add 2 (d + 2) 2).symm]
    _ = 2 ^ (d + 4) * d := rfl

end LocalQuantumFtToric
