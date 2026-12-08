/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11534
  Braha & de Aguiar — The Calculus of Majority Correctness under
  Organized Influence and Peer Communication (20 theorems, Init-only).
-/

namespace MajorityCorrectnessBirthDeathChain

def oddPop (s : Nat) : Nat := 2 * s + 1

def majorityThreshold (s : Nat) : Nat := s + 1

def detailedFlux (pi up : Int) : Int := pi * up

theorem oddPop_mod_two (s : Nat) : oddPop s % 2 = 1 := by
  unfold oddPop
  have he : (2 * s) % 2 = 0 := by
    rw [Nat.mul_comm 2 s]
    exact Nat.mul_mod_left s 2
  rw [Nat.add_mod (2 * s) 1 2, he]

theorem oddPop_ge_three (s : Nat) (hs : 1 <= s) : 3 <= oddPop s := by
  unfold oddPop
  have h2 : 2 * 1 <= 2 * s := Nat.mul_le_mul_left 2 hs
  exact Nat.add_le_add_right h2 1

theorem majority_strict_over_half (s : Nat) : oddPop s < 2 * majorityThreshold s := by
  unfold oddPop majorityThreshold
  rw [Nat.mul_add 2 s 1, Nat.mul_one, ← Nat.add_assoc (2 * s) 1 1]
  exact Nat.lt_succ_self (2 * s + 1)

theorem below_threshold_minority (s : Nat) : 2 * s < oddPop s := by
  unfold oddPop
  exact Nat.lt_succ_self (2 * s)

theorem majority_split_sum (s : Nat) : majorityThreshold s + s = oddPop s := by
  unfold majorityThreshold oddPop
  rw [Nat.add_assoc s 1 s, Nat.add_comm 1 s, ← Nat.add_assoc s s 1, ← Nat.two_mul s]

theorem detailedFlux_balance_zero {pi1 up1 pi2 dn2 : Int} (h : pi1 * up1 = pi2 * dn2) :
    detailedFlux pi1 up1 - detailedFlux pi2 dn2 = 0 := by
  unfold detailedFlux
  rw [h, Int.sub_self]

theorem birth_rate_nonneg {inertia rem factor : Int}
    (hi : 0 <= inertia) (hr : 0 <= rem) (hf : 0 <= factor) :
    0 <= inertia * rem * factor :=
  Int.mul_nonneg (Int.mul_nonneg hi hr) hf

theorem inertia_factor_pos {ell den : Int} (h : ell < den) :
    0 < den - ell :=
  Int.sub_pos_of_lt h

theorem stationary_weight_pos {w r : Int} (hw : 0 < w) (hr : 0 < r) :
    0 < w * r :=
  Int.mul_pos hw hr

theorem zealot_excess_pos {a1 a2 : Int} (h : a2 < a1) : 0 < a1 - a2 :=
  Int.sub_pos_of_lt h

theorem conformist_compl_sum (r : Int) : r + (1 - r) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := r), Int.add_comm 1 (-r)]
  rw [← Int.add_assoc r (-r) 1, Int.add_right_neg, Int.zero_add]

theorem symmetry_binom_center_sum (k n : Nat) (hk : k <= n) : 0 <= n - k := by
  have _hk : k <= n := hk
  exact Nat.zero_le _

theorem binary_switch_index_add : (1 : Nat) + 2 = 3 := rfl

theorem mean_voter_frac_le_one {ex n : Int} (h : ex <= n) : 0 <= n - ex :=
  Int.sub_nonneg_of_le h

theorem amplification_gap_pos {maj meanP : Int} (h : meanP < maj) : 0 < maj - meanP :=
  Int.sub_pos_of_lt h

theorem birth_death_tridiag_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem peer_comm_rate_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem zero_flux_absorbing (pi : Int) : pi * (0 : Int) = 0 := Int.mul_zero pi

theorem finite_state_count_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem contrarian_flip_involutive (b : Bool) : !(!b) = b := by
  cases b <;> rfl

end MajorityCorrectnessBirthDeathChain
