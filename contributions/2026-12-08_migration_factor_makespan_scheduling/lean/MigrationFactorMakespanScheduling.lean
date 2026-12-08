namespace MigrationFactorMakespanScheduling

/- Constructive Init-only formalization for arXiv:2612.11324 (Exponential lower bound on migration factor). -/

def pow2 : Nat → Nat
  | 0 => 1
  | k + 1 => 2 * pow2 k

def machCount (k : Nat) : Nat := pow2 k - 1
def refMakespan (k : Nat) : Nat := 880 * k
def migNum (k : Nat) : Nat := 165 * k * machCount k
def migRhsFour (k : Nat) : Nat := 4 * pow2 k
def minJobSize (k : Nat) : Nat := 55 * k
def maxJobSize (k : Nat) : Nat := 715 * k

theorem pow2_pos (k : Nat) : 0 < pow2 k := by
  induction k with
  | zero => decide
  | succ _ ih => exact Nat.mul_pos (by decide : 0 < 2) ih

theorem pow2_ge_four (k : Nat) (hk : 2 ≤ k) : 4 ≤ pow2 k := by
  induction k with
  | zero => contradiction
  | succ k ih =>
    cases k with
    | zero => contradiction
    | succ k' =>
      cases k' with
      | zero => decide
      | succ m =>
        have ih' : 4 ≤ pow2 (m + 2) := ih (Nat.le_add_left 2 m)
        unfold pow2
        exact Nat.le_trans ih' (Nat.le_trans (Nat.le_of_eq (Nat.one_mul _).symm)
          (Nat.mul_le_mul_right _ (by decide : 1 ≤ 2)))

theorem mach_count_pos (k : Nat) (hk : 1 ≤ k) : 0 < machCount k := by
  unfold machCount
  have hp : 2 ≤ pow2 k := by
    cases k with
    | zero => contradiction
    | succ m =>
      unfold pow2
      exact Nat.le_trans (by decide : 2 ≤ 2 * 1) (Nat.mul_le_mul_left 2 (pow2_pos m))
  exact Nat.sub_pos_of_lt hp

theorem ref_makespan_two : refMakespan 2 = 1760 := by decide

theorem cor_denom_two : 880 * 2 + 2 = 1762 := by decide

theorem eps_separation_exact (k : Nat) :
    880 * k < 880 * k + 1 := Nat.lt_succ_self (880 * k)

theorem min_le_max_job (k : Nat) : minJobSize k ≤ maxJobSize k := by
  unfold minJobSize maxJobSize
  exact Nat.mul_le_mul_right k (by decide : 55 ≤ 715)

theorem max_job_lt_makespan (k : Nat) (hk : 1 ≤ k) :
    maxJobSize k < refMakespan k := by
  unfold maxJobSize refMakespan
  have hdiff : 715 * k + 165 * k = 880 * k := (Nat.add_mul 715 165 k).symm
  have hpos : 0 < 165 * k := Nat.mul_pos (by decide : 0 < 165) hk
  rw [← hdiff]
  exact Nat.lt_add_of_pos_right hpos

theorem mig_beats_pow2_at_k2 : migRhsFour 2 < migNum 2 := by decide

theorem mig_beats_pow2_at_k3 : migRhsFour 3 < migNum 3 := by decide

theorem mig_beats_pow2_at_k4 : migRhsFour 4 < migNum 4 := by decide

theorem mig_rhs_step (k : Nat) : migRhsFour (k + 1) = 2 * migRhsFour k := by
  change 4 * (2 * pow2 k) = 2 * (4 * pow2 k)
  exact Nat.mul_left_comm 4 2 (pow2 k)

theorem mach_count_ge_three (k : Nat) (hk : 2 ≤ k) : 3 ≤ machCount k := by
  unfold machCount
  exact Nat.sub_le_sub_right (pow2_ge_four k hk) 1

theorem four_pow2_le_six_mach (k : Nat) (hk : 2 ≤ k) :
    4 * pow2 k ≤ 6 * machCount k := by
  unfold machCount
  have hp4 : 4 ≤ pow2 k := pow2_ge_four k hk
  have hp1 : 1 ≤ pow2 k := Nat.le_trans (by decide : 1 ≤ 4) hp4
  have h1 : 4 * pow2 k + 6 ≤ 6 * pow2 k := by
    have hsplit : 4 * pow2 k + 2 * pow2 k = 6 * pow2 k := (Nat.add_mul 4 2 (pow2 k)).symm
    rw [← hsplit]
    exact Nat.add_le_add_left (Nat.le_trans (by decide : 6 ≤ 2 * 4) (Nat.mul_le_mul_left 2 hp4)) _
  have hsub : 6 * (pow2 k - 1) + 6 = 6 * pow2 k := by
    calc
      6 * (pow2 k - 1) + 6 = 6 * (pow2 k - 1) + 6 * 1 := by rw [Nat.mul_one]
      _ = 6 * ((pow2 k - 1) + 1) := (Nat.mul_add 6 (pow2 k - 1) 1).symm
      _ = 6 * pow2 k := by rw [Nat.sub_add_cancel hp1]
  have hsum_le : 4 * pow2 k + 6 ≤ 6 * (pow2 k - 1) + 6 := by
    rw [hsub]
    exact h1
  exact Nat.le_of_add_le_add_right hsum_le

theorem mig_beats_pow2_general (k : Nat) (hk : 2 ≤ k) :
    migRhsFour k < migNum k := by
  have h1 : migRhsFour k ≤ 6 * machCount k := four_pow2_le_six_mach k hk
  have hmpos : 0 < machCount k := Nat.lt_of_lt_of_le (by decide : 0 < 3) (mach_count_ge_three k hk)
  have hk2 : 330 ≤ 165 * k := Nat.le_trans (by decide : 330 ≤ 165 * 2) (Nat.mul_le_mul_left 165 hk)
  have hlt : 6 < 165 * k := Nat.lt_of_lt_of_le (by decide : 6 < 330) hk2
  have hmul : 6 * machCount k < 165 * k * machCount k := by
    have h7 : 6 + 1 ≤ 165 * k := hlt
    have h1m : 6 * machCount k + machCount k = (6 + 1) * machCount k := by
      calc
        6 * machCount k + machCount k = 6 * machCount k + 1 * machCount k := by rw [Nat.one_mul]
        _ = (6 + 1) * machCount k := (Nat.add_mul 6 1 (machCount k)).symm
    have hge : 6 * machCount k + 1 ≤ 6 * machCount k + machCount k := Nat.add_le_add_left hmpos _
    exact Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le (Nat.lt_succ_self _) hge)
      (by rw [h1m]; exact Nat.mul_le_mul_right (machCount k) h7)
  exact Nat.lt_of_le_of_lt h1 hmul

theorem mig_monotone_k (k1 k2 : Nat) (h : k1 ≤ k2) (hm : machCount k1 ≤ machCount k2) :
    migNum k1 ≤ migNum k2 := by
  unfold migNum
  exact Nat.mul_le_mul (Nat.mul_le_mul_left 165 h) hm

theorem mach_count_plus_one (k : Nat) : machCount k + 1 = pow2 k :=
  Nat.sub_add_cancel (pow2_pos k)

theorem stanley_step_gap_pos (a b : Nat) (h : b < 2 * a) :
    0 < 2 * a - b := Nat.sub_pos_of_lt h

theorem makespan_scale_monotone (k1 k2 : Nat) (h : k1 ≤ k2) :
    refMakespan k1 ≤ refMakespan k2 :=
  Nat.mul_le_mul_left 880 h

theorem mig_num_pos (k : Nat) (hk : 1 ≤ k) : 0 < migNum k :=
  Nat.mul_pos (Nat.mul_pos (by decide : 0 < 165) hk) (mach_count_pos k hk)

end MigrationFactorMakespanScheduling
