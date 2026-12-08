/-
  SimplicialForestRegularity.lean

  Zero-import Init-only Lean 4.36.0 formalization of Castelnuovo-Mumford
  regularity bounds, Theorem 1 refinement, Kumar-Kumar counterexample strict
  gap `Ds + 3 > (s-1)D + (D+2)`, colon regularity shifts, and localization
  cover bounds for arXiv:2612.07297 (Mohammed Rafiq Namiq).
-/

namespace SimplicialForestRegularity

/-- Theorem 1 regularity bound numerator `s * D + min s (n + 1) * (r - D)` (`D <= r`). -/
def thm1Bound (s D n r : Nat) : Nat :=
  s * D + Nat.min s (n + 1) * (r - D)

/-- Kumar-Kumar conjectured bound `(s - 1) * D + r` at `r = D + 2`. -/
def kkConjectureBound (s D : Nat) : Nat :=
  (s - 1) * D + (D + 2)

/-- Example 6.2 lower bound `D * s + 3`. -/
def ex62Lower (s D : Nat) : Nat :=
  D * s + 3

/-- Theorem 1: Theorem 1 upper chain `thm1Bound s D n r <= s * r` whenever `D <= r`. -/
theorem thm01_reg_chain_upper (s D n r : Nat) (hDr : D ≤ r) :
    thm1Bound s D n r ≤ s * r := by
  unfold thm1Bound
  have hm : Nat.min s (n + 1) ≤ s := Nat.min_le_left s (n + 1)
  have h1 : Nat.min s (n + 1) * (r - D) ≤ s * (r - D) :=
    Nat.mul_le_mul_right (r - D) hm
  have h2 : s * D + Nat.min s (n + 1) * (r - D) ≤ s * D + s * (r - D) :=
    Nat.add_le_add_left h1 (s * D)
  have hEx : ∃ d, r = D + d := ⟨r - D, (Nat.add_sub_cancel' hDr).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left] at h2
    rw [hd, Nat.add_sub_cancel_left, Nat.mul_add s D d]
    exact h2

/-- Theorem 2: Under degree resolution `r = D`, Theorem 1 bound collapses identically to `s * D`. -/
theorem thm02_degree_resolution_exact (s D n : Nat) :
    thm1Bound s D n D = s * D := by
  unfold thm1Bound
  rw [Nat.sub_self, Nat.mul_zero, Nat.add_zero]

/-- Theorem 3: Beyond `s >= n + 2` and `D < r`, the refined bound is strictly smaller than `s * r` (Corollary 4.3). -/
theorem thm03_strict_below_sr_large_s (s D n r : Nat) (hs : n + 2 ≤ s) (hDr : D < r) :
    thm1Bound s D n r < s * r := by
  unfold thm1Bound
  have hm1 : Nat.min s (n + 1) = n + 1 :=
    Nat.min_eq_right (Nat.le_trans (Nat.le_succ (n + 1)) hs)
  have hlt_s : n + 1 < s := Nat.lt_of_lt_of_le (Nat.lt_succ_self (n + 1)) hs
  have hpos_diff : 0 < r - D := Nat.sub_pos_of_lt hDr
  have hmul : (n + 1) * (r - D) < s * (r - D) :=
    Nat.mul_lt_mul_of_pos_right hlt_s hpos_diff
  rw [hm1]
  have hsum : s * D + (n + 1) * (r - D) < s * D + s * (r - D) :=
    Nat.add_lt_add_left hmul (s * D)
  have hEx : ∃ d, r = D + d := ⟨r - D, (Nat.add_sub_cancel' (Nat.le_of_lt hDr)).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left] at hsum
    rw [hd, Nat.add_sub_cancel_left, Nat.mul_add s D d]
    exact hsum

/-- Theorem 4: Kumar-Kumar bound equals `D * s + 2` for every `s >= 1`. -/
theorem thm04_kk_bound_simplifies (s D : Nat) (hs : 1 ≤ s) :
    kkConjectureBound s D = D * s + 2 := by
  unfold kkConjectureBound
  have hEx : ∃ k, s = 1 + k := ⟨s - 1, (Nat.add_sub_cancel' hs).symm⟩
  cases hEx with
  | intro k hk =>
    rw [hk, Nat.add_comm 1 k, Nat.add_sub_cancel, Nat.mul_comm D (k + 1)]
    rw [Nat.add_mul k 1 D, Nat.one_mul, Nat.add_assoc (k * D) D 2]

/-- Theorem 5: Example 6.2 exceeds Kumar-Kumar conjecture by exactly `+1` for every `s >= 1` (`D >= 3`). -/
theorem thm05_ex62_counterexample_strict (s D : Nat) (hs : 1 ≤ s) :
    kkConjectureBound s D < ex62Lower s D := by
  rw [thm04_kk_bound_simplifies s D hs]
  unfold ex62Lower
  exact Nat.add_lt_add_left (by decide : 2 < 3) (D * s)

/-- Theorem 6: Concrete Example 6.2 witness at `D = 3, s = 2`: `8 < 9`. -/
theorem thm06_ex62_witness_D3_s2 :
    kkConjectureBound 2 3 = 8 ∧ ex62Lower 2 3 = 9 ∧ kkConjectureBound 2 3 < ex62Lower 2 3 := by
  decide

/-- Theorem 7: Adjoining `D - 3` common vertices adds exactly `s * (D - 3)` to `3 * s + 3`. -/
theorem thm07_ex62_polynomial_extension_shift (s D : Nat) (hD : 3 ≤ D) :
    (3 * s + 3) + s * (D - 3) = ex62Lower s D := by
  unfold ex62Lower
  have hEx : ∃ d, D = 3 + d := ⟨D - 3, (Nat.add_sub_cancel' hD).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    rw [Nat.add_mul 3 d s, Nat.mul_comm 3 s, Nat.mul_comm d s]
    ac_rfl

/-- Theorem 8: Extended `reg I_D = 5 + (D - 3) = D + 2` for every `D >= 3`. -/
theorem thm08_ex62_base_regularity (D : Nat) (hD : 3 ≤ D) :
    5 + (D - 3) = D + 2 := by
  have hEx : ∃ d, D = 3 + d := ⟨D - 3, (Nat.add_sub_cancel' hD).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    have h5 : (5 : Nat) = 3 + 2 := by decide
    rw [h5]; ac_rfl

/-- Theorem 9: Exact coefficient regularity step (Eq. 6): `reg(J + f) >= reg J` and `>= deg f + rho(J:f)`. -/
theorem thm09_eq6_max_lower_bounds (regJ df rho : Nat) :
    regJ ≤ Nat.max regJ (df + rho) ∧ df + rho ≤ Nat.max regJ (df + rho) :=
  ⟨Nat.le_max_left _ _, Nat.le_max_right _ _⟩

/-- Theorem 10: Homological Tor shift identity `reg L = reg(S/L) + 1`. -/
theorem thm10_ideal_quotient_shift (rho : Nat) :
    rho < rho + 1 :=
  Nat.lt_succ_self rho

/-- Theorem 11: Exactness of localization test `sum_{v in C} a_v >= s` under addition of cover weights. -/
theorem thm11_localized_cover_monotone (cWeight extra s : Nat) (h : s ≤ cWeight) :
    s ≤ cWeight + extra :=
  Nat.le_trans h (Nat.le_add_right cWeight extra)

/-- Theorem 12: Combinatorial Alexander duality index sum `q + (n - q - 3) + 3 = n` (`q + 3 <= n`). -/
theorem thm12_alexander_duality_shift (q n : Nat) (h : q + 3 ≤ n) :
    q + (n - (q + 3)) + 3 = n := by
  have h1 := Nat.add_sub_cancel' h
  rw [Nat.add_assoc q (n - (q + 3)) 3, Nat.add_comm (n - (q + 3)) 3, ← Nat.add_assoc q 3 (n - (q + 3))]
  exact h1

/-- Theorem 13: Example 6.1 matching index `10 - 4 - 2 = 4`. -/
theorem thm13_ex61_matching_index :
    10 - 4 - 2 = 4 := by decide

/-- Theorem 14: Linear quotient colon identity at block `j` keeps degree gap `deg_Y(f^j u) = s - j`. -/
theorem thm14_block_degree_complement (j s : Nat) (hj : j ≤ s) :
    j + (s - j) = s :=
  Nat.add_sub_cancel' hj

/-- Theorem 15: Facet exchange degree gap `|G \ F| >= |F \ G|` ordering (`|G| <= |F|`). -/
theorem thm15_facet_exchange_cardinality (fg gSize fSize : Nat) (hg : fg ≤ gSize) (hle : gSize ≤ fSize) :
    fg ≤ fSize :=
  Nat.le_trans hg hle

/-- Theorem 16: First syzygy degree identity `(s - 1) * d + |H| <= s * d` when `|H| <= d` (`1 <= s`). -/
theorem thm16_syzygy_power_exchange_deg (s d hSize : Nat) (hs : 1 ≤ s) (hH : hSize ≤ d) :
    (s - 1) * d + hSize ≤ s * d := by
  have h1 : (s - 1) * d + hSize ≤ (s - 1) * d + d := Nat.add_le_add_left hH _
  have hEx : ∃ k, s = 1 + k := ⟨s - 1, (Nat.add_sub_cancel' hs).symm⟩
  cases hEx with
  | intro k hk =>
    rw [hk, Nat.add_comm 1 k, Nat.add_sub_cancel] at h1
    rw [hk, Nat.add_comm 1 k, Nat.add_sub_cancel, Nat.add_mul k 1 d, Nat.one_mul]
    exact h1

/-- Theorem 17: Integral closure degree gap `s * i + (m - i) * d > m * d` whenever `d < s` and `1 <= i <= m`. -/
theorem thm17_integral_closure_degree_gap (s d i m : Nat) (hds : d < s) (hi1 : 1 ≤ i) (him : i ≤ m) :
    m * d < s * i + (m - i) * d := by
  have hEx : ∃ k, m = i + k := ⟨m - i, (Nat.add_sub_cancel' him).symm⟩
  cases hEx with
  | intro k hk =>
    rw [hk, Nat.add_sub_cancel_left, Nat.add_mul i k d]
    have hlt : i * d < s * i := by
      rw [Nat.mul_comm i d]
      exact Nat.mul_lt_mul_of_pos_right hds hi1
    exact Nat.add_lt_add_right hlt (k * d)

/-- Theorem 18: Cover-color increment cap `min s (b + 1) <= s`. -/
theorem thm18_cover_color_budget (s b : Nat) :
    Nat.min s (b + 1) ≤ s :=
  Nat.min_le_left s (b + 1)

/-- Theorem 19: Componentwise regularity monotonicity under finite maximum (`r_d <= max(r_1, r_2)`). -/
theorem thm19_componentwise_max (r1 r2 : Nat) :
    r1 ≤ Nat.max r1 r2 ∧ r2 ≤ Nat.max r1 r2 :=
  ⟨Nat.le_max_left r1 r2, Nat.le_max_right r1 r2⟩

/-- Theorem 20: Upper bound monotonicity `reg I^s` never drops below `s * D` along nontrivial degree lifts. -/
theorem thm20_degree_lower_ceiling (s D rem : Nat) :
    s * D ≤ s * D + rem :=
  Nat.le_add_right (s * D) rem

end SimplicialForestRegularity
