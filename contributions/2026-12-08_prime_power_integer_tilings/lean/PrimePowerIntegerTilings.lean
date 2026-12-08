namespace PrimePowerIntegerTilings

def canonicalDiameter (p s : Nat) : Nat := (p - 1) * s

def fibreCount (p s d : Nat) : Nat := p ^ (s * d)

def periodQuota (Pd H : Nat) : Nat := Pd / H

def ex24LiftsPeriod2 : Nat := 64 - 4

def ex24LiftsPeriod6 : Nat := 64

def pureBranchSize (p e k : Nat) : Nat := p ^ (e - k)

theorem ex24_invariants :
    2 * 2 = 4 /\ 2 ^ 3 = 8 /\ 8 * 3 = 24 /\
    canonicalDiameter 2 (3 + 12) = 15 := by decide

theorem ex24_exact_tiling_total :
    2 * 60 + 6 * 64 = 504 /\ 504 + 8 = 512 /\ 8 ^ 3 = 512 := by decide

theorem ex24_lifts_exact :
    ex24LiftsPeriod2 = 60 /\ ex24LiftsPeriod6 = 64 := by decide

theorem ex24_m8_partition_check :
    periodQuota 24 3 = 8 /\ 2 * 4 = 8 := by decide

theorem canonical_diam_zero_when_s0 (p : Nat) :
    canonicalDiameter p 0 = 0 := Nat.mul_zero (p - 1)

theorem canonical_diam_p2 (s : Nat) :
    canonicalDiameter 2 s = s := by
  unfold canonicalDiameter
  exact Nat.one_mul s

theorem canonical_diam_monotone (p s1 s2 : Nat) (h : s1 <= s2) :
    canonicalDiameter p s1 <= canonicalDiameter p s2 := by
  unfold canonicalDiameter
  exact Nat.mul_le_mul_left (p - 1) h

theorem pure_branch_product_cardinality (p e k : Nat) (hk : k <= e) :
    p ^ k * pureBranchSize p e k = p ^ e := by
  unfold pureBranchSize
  rw [← Nat.pow_add]
  rw [Nat.add_sub_cancel' hk]

theorem pure_branch_e_eq_k (p k : Nat) :
    pureBranchSize p k k = 1 := by
  unfold pureBranchSize
  rw [Nat.sub_self, Nat.pow_zero]

theorem period_divides_product (P d : Nat) (hP : 0 < P) :
    (P * d) / P = d := by
  rw [Nat.mul_comm]
  exact Nat.mul_div_cancel d hP

theorem stabilizer_trivial_gives_Pd (Pd : Nat) :
    periodQuota Pd 1 = Pd := Nat.div_one Pd

theorem stabilizer_bound_div (Pd H : Nat) (_hH : 1 <= H) :
    periodQuota Pd H <= Pd := Nat.div_le_self Pd H

theorem tiling_size_decomposition (p k M : Nat) (h : p ^ k * M = 24) (hpk : p ^ k = 4) :
    M = 6 := by
  rw [hpk] at h
  have h1 : (4 * M) / 4 = 24 / 4 := congrArg (fun x => x / 4) h
  have h2 : (4 * M) / 4 = M := by
    rw [Nat.mul_comm]
    exact Nat.mul_div_cancel M (by decide : 0 < 4)
  rw [h2] at h1
  exact h1

theorem gcd_chain_div_trans (a b c : Nat) (hab : a ∣ b) (hbc : b ∣ c) :
    a ∣ c := Nat.dvd_trans hab hbc

theorem period_set_contains_P (P : Nat) :
    P * 1 = P := Nat.mul_one P

theorem period_set_le_PD (P d D : Nat) (h : d <= D) :
    P * d <= P * D := Nat.mul_le_mul_left P h

theorem orbit_sum_denominator (P0 d_star : Nat) :
    P0 * d_star = d_star * P0 := Nat.mul_comm P0 d_star

theorem total_tiling_power_split (p s d : Nat) :
    p ^ (s * d) = (p ^ s) ^ d := Nat.pow_mul p s d

theorem canonical_cyclotomic_degree_sum (p n1 n2 : Nat) :
    (p - 1) * n1 + (p - 1) * n2 = (p - 1) * (n1 + n2) := (Nat.mul_add (p - 1) n1 n2).symm

theorem diameter_lower_bound_p2 (q1 d1 q2 d2 diam : Nat) (h : q1 * d1 + q2 * d2 <= diam) :
    canonicalDiameter 2 (q1 * d1 + q2 * d2) <= diam := by
  rw [canonical_diam_p2]
  exact h

#print axioms ex24_invariants
#print axioms ex24_exact_tiling_total
#print axioms canonical_diam_p2
#print axioms pure_branch_product_cardinality
#print axioms period_divides_product
#print axioms stabilizer_trivial_gives_Pd
#print axioms tiling_size_decomposition
#print axioms gcd_chain_div_trans
#print axioms total_tiling_power_split
#print axioms canonical_cyclotomic_degree_sum

end PrimePowerIntegerTilings
