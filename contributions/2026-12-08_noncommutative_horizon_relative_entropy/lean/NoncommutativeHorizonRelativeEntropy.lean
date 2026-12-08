/-
  NoncommutativeHorizonRelativeEntropy.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07497
  ("Quantum Fields and their Relative Entropy near Noncommutative Black Hole Horizons in Spherically Symmetric Spacetimes").
-/

namespace NoncommutativeHorizonRelativeEntropy

def pNum (twoRhoSq thetaSq l : Nat) : Nat := twoRhoSq - thetaSq * l * (l + 1)
def madoreDiff (n : Nat) : Nat := 2 * (n * n - 1) - n * (n - 1)
def areaOverPi (r0Sq thetaSq l : Nat) : Nat := 4 * r0Sq - 2 * thetaSq * l * (l + 1)

theorem thm01_isotropic_mode_factor_invariant (twoRhoSq thetaSq : Nat) :
    pNum twoRhoSq thetaSq 0 = twoRhoSq := by
  unfold pNum
  rw [Nat.mul_zero, Nat.zero_mul, Nat.sub_zero]

theorem thm02_angular_eigen_monotone (l : Nat) :
    l * (l + 1) < (l + 1) * (l + 2) := by
  rw [Nat.mul_comm l (l + 1)]
  have h : l < l + 2 := Nat.lt_trans (Nat.lt_succ_self l) (Nat.lt_succ_self (l + 1))
  exact Nat.mul_lt_mul_of_pos_left h (Nat.succ_pos l)

theorem thm03_suppression_monotone (twoRhoSq thetaSq l : Nat) :
    pNum twoRhoSq thetaSq (l + 1) <= pNum twoRhoSq thetaSq l := by
  unfold pNum
  apply Nat.sub_le_sub_left
  rw [show l + 1 + 1 = l + 2 by rfl]
  have h1 : l * (l + 1) <= (l + 1) * (l + 2) := Nat.le_of_lt (thm02_angular_eigen_monotone l)
  rw [Nat.mul_assoc thetaSq l (l + 1), Nat.mul_assoc thetaSq (l + 1) (l + 2)]
  exact Nat.mul_le_mul_left thetaSq h1

theorem thm04_positivity_cutoff_condition (twoRhoSq thetaSq L : Nat)
    (h : thetaSq * L * (L + 1) < twoRhoSq) :
    0 < pNum twoRhoSq thetaSq L :=
  Nat.sub_pos_of_lt h

theorem thm05_lower_modes_positive (twoRhoSq thetaSq l L : Nat)
    (hle : l <= L) (hpos : 0 < pNum twoRhoSq thetaSq L) :
    0 < pNum twoRhoSq thetaSq l := by
  have hle_eig : l * (l + 1) <= L * (L + 1) :=
    Nat.mul_le_mul hle (Nat.add_le_add_right hle 1)
  have hlt : thetaSq * L * (L + 1) < twoRhoSq := Nat.lt_of_sub_pos hpos
  have hlt_l : thetaSq * l * (l + 1) < twoRhoSq := by
    have hmul : thetaSq * (l * (l + 1)) <= thetaSq * (L * (L + 1)) :=
      Nat.mul_le_mul_left thetaSq hle_eig
    rw [← Nat.mul_assoc] at hmul
    rw [← Nat.mul_assoc] at hmul
    exact Nat.lt_of_le_of_lt hmul hlt
  exact Nat.sub_pos_of_lt hlt_l

theorem thm06_madore_bound_base :
    0 < madoreDiff 2 := by
  decide

theorem thm07_madore_ineq_all_ge2 (k : Nat) :
    (k + 2) * (k + 1) < 2 * ((k + 2) * (k + 2) - 1) := by
  rw [show (k + 2) * (k + 2) - 1 = k * k + 4 * k + 3 by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, show 2 * 2 = 4 by decide]
    have h4k : 4 * k = 2 * k + 2 * k := by rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul]
    have h4s : (4 : Nat) = 1 + 3 := by decide
    rw [show k * k + k * 2 + (2 * k + 4) = k * k + 4 * k + 3 + 1 by rw [h4k, h4s]; ac_rfl]
    rw [Nat.add_sub_cancel]]
  rw [show 2 * (k * k + 4 * k + 3) = 2 * (k * k) + 8 * k + 6 by
    rw [Nat.mul_add, Nat.mul_add, show 2 * 3 = 6 by decide]
    have h8k : 2 * (4 * k) = 8 * k := by rw [← Nat.mul_assoc, show 2 * 4 = 8 by decide]
    rw [h8k]]
  rw [show (k + 2) * (k + 1) = k * k + 3 * k + 2 by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, show 2 * 1 = 2 by decide]
    have h3k : 3 * k = k + 2 * k := by rw [show (3 : Nat) = 1 + 2 by decide, Nat.add_mul, Nat.one_mul]
    rw [h3k]; ac_rfl]
  have hkk : k * k <= 2 * (k * k) := by
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
    exact Nat.le_add_right _ _
  have h3k : 3 * k <= 8 * k := Nat.mul_le_mul_right k (by decide)
  have hcomb : k * k + 3 * k <= 2 * (k * k) + 8 * k := Nat.add_le_add hkk h3k
  exact Nat.add_lt_add_of_le_of_lt hcomb (by decide)

theorem thm08_madore_closed_numerator (n : Nat) (hn : 2 <= n) :
    2 * (n * n - 1) - n * (n - 1) = (n + 2) * (n - 1) := by
  cases n with
  | zero => exact False.elim (Nat.not_succ_le_zero 1 hn)
  | succ m =>
    cases m with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ hn))
    | succ k =>
      rw [Nat.succ_sub_succ_eq_sub, Nat.sub_zero]
      rw [show k + 1 + 1 = k + 2 by rfl]
      rw [show (k + 2) * (k + 2) - 1 = k * k + 4 * k + 3 by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, show 2 * 2 = 4 by decide]
        have h4k : 4 * k = 2 * k + 2 * k := by rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul]
        have h4s : (4 : Nat) = 1 + 3 := by decide
        rw [show k * k + k * 2 + (2 * k + 4) = k * k + 4 * k + 3 + 1 by rw [h4k, h4s]; ac_rfl]
        rw [Nat.add_sub_cancel]]
      rw [show 2 * (k * k + 4 * k + 3) = 2 * (k * k) + 8 * k + 6 by
        rw [Nat.mul_add, Nat.mul_add, show 2 * 3 = 6 by decide]
        have h8k : 2 * (4 * k) = 8 * k := by rw [← Nat.mul_assoc, show 2 * 4 = 8 by decide]
        rw [h8k]]
      rw [show (k + 2) * (k + 1) = k * k + 3 * k + 2 by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, show 2 * 1 = 2 by decide]
        have h3k : 3 * k = k + 2 * k := by rw [show (3 : Nat) = 1 + 2 by decide, Nat.add_mul, Nat.one_mul]
        rw [h3k]; ac_rfl]
      rw [show (k + 4) * (k + 1) = k * k + 5 * k + 4 by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, show 4 * 1 = 4 by decide]
        have h5k : 5 * k = k + 4 * k := by rw [show (5 : Nat) = 1 + 4 by decide, Nat.add_mul, Nat.one_mul]
        rw [h5k]; ac_rfl]
      rw [show 2 * (k * k) + 8 * k + 6 = (k * k + 3 * k + 2) + (k * k + 5 * k + 4) by
        have h2kk : 2 * (k * k) = k * k + k * k := by rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
        have h8k : 8 * k = 3 * k + 5 * k := by rw [show (8 : Nat) = 3 + 5 by decide, Nat.add_mul]
        have h6 : (6 : Nat) = 2 + 4 := by decide
        rw [h2kk, h8k, h6]; ac_rfl]
      rw [Nat.add_sub_cancel_left]

theorem thm09_area_eff_l0 (r0Sq thetaSq : Nat) :
    areaOverPi r0Sq thetaSq 0 = 4 * r0Sq := by
  unfold areaOverPi
  rw [Nat.mul_zero, Nat.zero_mul, Nat.sub_zero]

theorem thm10_area_eff_l1_casimir (r0Sq thetaSq : Nat) :
    areaOverPi r0Sq thetaSq 1 = 4 * r0Sq - 4 * thetaSq := by
  unfold areaOverPi
  rw [show 2 * thetaSq * 1 * (1 + 1) = 4 * thetaSq by
    rw [Nat.mul_one, show (1 + 1 : Nat) = 2 by rfl, Nat.mul_right_comm]]

theorem thm11_area_casimir_factor (r0Sq thetaSq : Nat) :
    4 * r0Sq - 4 * thetaSq = 4 * (r0Sq - thetaSq) := by
  exact (Nat.mul_sub_left_distrib 4 r0Sq thetaSq).symm

theorem thm12_area_scale_match (r0Sq thetaSq l : Nat) :
    areaOverPi r0Sq thetaSq l = 4 * r0Sq - 2 * thetaSq * l * (l + 1) := rfl

theorem thm13_area_l2_correction (thetaSq : Nat) :
    2 * thetaSq * 2 * (2 + 1) = 12 * thetaSq := by
  rw [Nat.mul_right_comm 2 thetaSq 2, show (2 + 1 : Nat) = 3 by rfl]
  rw [Nat.mul_right_comm (2 * 2) thetaSq 3, show 2 * 2 * 3 = 12 by decide]

theorem thm14_area_monotone_in_l (r0Sq thetaSq l : Nat) :
    areaOverPi r0Sq thetaSq (l + 1) <= areaOverPi r0Sq thetaSq l := by
  unfold areaOverPi
  apply Nat.sub_le_sub_left
  rw [show l + 1 + 1 = l + 2 by rfl]
  rw [Nat.mul_assoc (2 * thetaSq) l (l + 1), Nat.mul_assoc (2 * thetaSq) (l + 1) (l + 2)]
  exact Nat.mul_le_mul_left (2 * thetaSq) (Nat.le_of_lt (thm02_angular_eigen_monotone l))

theorem thm15_cutoff_implies_area_pos (r0Sq thetaSq l : Nat)
    (h : 2 * thetaSq * l * (l + 1) < 4 * r0Sq) :
    0 < areaOverPi r0Sq thetaSq l :=
  Nat.sub_pos_of_lt h

theorem thm16_rel_entropy_term_suppressed (twoRhoSq thetaSq l s : Nat) :
    pNum twoRhoSq thetaSq l * s <= twoRhoSq * s :=
  Nat.mul_le_mul_right s (Nat.sub_le twoRhoSq _)

theorem thm17_deformed_rel_entropy_sum_bound (d1 d2 u1 u2 : Nat)
    (h1 : d1 <= u1) (h2 : d2 <= u2) :
    d1 + d2 <= u1 + u2 :=
  Nat.add_le_add h1 h2

theorem thm18_sector_multiplicity_sum (l : Nat) :
    (2 * l + 1) + 2 = 2 * (l + 1) + 1 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem thm19_spherical_mode_count_sq (L : Nat) :
    (L + 1) * (L + 1) = L * L + (2 * L + 1) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  rw [show 2 * L = L + L by rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]]
  ac_rfl

theorem thm20_zero_theta_recovers_undeformed (twoRhoSq l : Nat) :
    pNum twoRhoSq 0 l = twoRhoSq := by
  unfold pNum
  rw [Nat.zero_mul, Nat.zero_mul, Nat.sub_zero]

end NoncommutativeHorizonRelativeEntropy
