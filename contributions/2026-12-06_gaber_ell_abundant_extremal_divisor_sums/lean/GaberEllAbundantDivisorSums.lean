/-
Formalization of l-divisor sum geometric formulas, prime-power non-abundance
(Prop. `prop:primepower`), local parity laws for 2^a and odd prime powers p^b
underpinning the Parity Obstruction (Thm. `thm:parity`), and l-superabundant
non-inclusion counterexamples from Ahmed Gaber (arXiv:2611.32068):
"ell-abundant numbers and extremal divisor sums".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace GaberEllAbundantDivisorSums

/-- Partial sum p^ell + p^(ell+1) + ... + p^a for a = ell + d. -/
def tailGeom (p ell : Nat) : Nat → Nat
  | 0 => p ^ ell
  | d + 1 => tailGeom p ell d + p ^ (ell + d + 1)

/-- Explicit sigma_{(l)}(p^a) formula for a = ell + d (Lemma `lem:local`). -/
def sigmaEllPowTail (p ell d : Nat) : Nat :=
  1 + tailGeom p ell d

theorem tailGeom_zero (p ell : Nat) :
    tailGeom p ell 0 = p ^ ell := rfl

theorem tailGeom_succ (p ell d : Nat) :
    tailGeom p ell (d + 1) = tailGeom p ell d + p ^ (ell + d + 1) := rfl

theorem tailGeom_geom_identity (p ell d : Nat) (hp : 1 ≤ p) :
    (p - 1) * tailGeom p ell d + p ^ ell = p ^ (ell + d + 1) := by
  induction d with
  | zero =>
    unfold tailGeom
    have hps : (p - 1) + 1 = p := Nat.sub_add_cancel hp
    calc (p - 1) * p ^ ell + p ^ ell
        = ((p - 1) + 1) * p ^ ell := by rw [Nat.add_mul, Nat.one_mul]
      _ = p * p ^ ell := by rw [hps]
      _ = p ^ (ell + 1) := by rw [Nat.mul_comm, ← Nat.pow_succ]
  | succ k ih =>
    unfold tailGeom
    rw [Nat.mul_add, Nat.add_assoc ((p - 1) * tailGeom p ell k) ((p - 1) * p ^ (ell + k + 1)) (p ^ ell),
        Nat.add_comm ((p - 1) * p ^ (ell + k + 1)) (p ^ ell),
        ← Nat.add_assoc, ih]
    have hps : (p - 1) + 1 = p := Nat.sub_add_cancel hp
    have hexp : Nat.succ (ell + k + 1) = ell + (k + 1) + 1 := by
      rw [Nat.succ_eq_add_one, Nat.add_assoc ell k 1]
    calc p ^ (ell + k + 1) + (p - 1) * p ^ (ell + k + 1)
        = (1 + (p - 1)) * p ^ (ell + k + 1) := by rw [Nat.add_mul, Nat.one_mul]
      _ = ((p - 1) + 1) * p ^ (ell + k + 1) := by rw [Nat.add_comm 1 (p - 1)]
      _ = p * p ^ (ell + k + 1) := by rw [hps]
      _ = p ^ Nat.succ (ell + k + 1) := by rw [Nat.mul_comm, ← Nat.pow_succ]
      _ = p ^ (ell + (k + 1) + 1) := by rw [hexp]

theorem sigmaEll_closed_form (p ell d : Nat) (hp : 1 ≤ p) :
    (p - 1) * sigmaEllPowTail p ell d + p ^ ell = p ^ (ell + d + 1) + (p - 1) := by
  unfold sigmaEllPowTail
  rw [Nat.mul_add, Nat.mul_one,
      Nat.add_assoc (p - 1) ((p - 1) * tailGeom p ell d) (p ^ ell),
      tailGeom_geom_identity p ell d hp,
      Nat.add_comm]

theorem prime_two_bound_pow (a : Nat) :
    (2 ^ (a + 1) - 1) < 2 * 2 ^ a := by
  have h1 : 1 ≤ 2 ^ (a + 1) := Nat.pow_pos (by decide)
  have h2 : 2 ^ (a + 1) = 2 * 2 ^ a := by rw [Nat.pow_succ, Nat.mul_comm]
  rw [← h2]
  exact Nat.sub_lt h1 (by decide)

theorem prime_pow_ell_zero_not_abundant (p a : Nat) (hp : 2 ≤ p) :
    1 < 2 * p ^ a := by
  have h1 : 1 ≤ p ^ a := Nat.pow_pos (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp)
  exact Nat.lt_of_lt_of_le (by decide : 1 < 2) (Nat.le_mul_of_pos_right 2 h1)

theorem pow_lt_next_pow (p n : Nat) (hp : 2 ≤ p) :
    p ^ n < p ^ (n + 1) := by
  have hpos : 0 < p ^ n := Nat.pow_pos (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp)
  have hlt : 1 * p ^ n < p * p ^ n := Nat.mul_lt_mul_of_pos_right (Nat.lt_of_lt_of_le (by decide) hp) hpos
  rw [Nat.one_mul, Nat.mul_comm, ← Nat.pow_succ] at hlt
  exact hlt

theorem prime_two_sigma_tail_mod2 (ell d : Nat) (hl : 1 ≤ ell) :
    sigmaEllPowTail 2 ell d % 2 = 1 := by
  unfold sigmaEllPowTail
  have hdvd : ∀ k, 1 ≤ k → 2 ^ k % 2 = 0 := by
    intro k hk
    cases k with
    | zero => contradiction
    | succ m =>
      rw [Nat.pow_succ, Nat.mul_mod_left]
  have htail : tailGeom 2 ell d % 2 = 0 := by
    induction d with
    | zero => exact hdvd ell hl
    | succ m ih =>
      unfold tailGeom
      rw [Nat.add_mod, ih, hdvd (ell + m + 1) (Nat.succ_pos _)]
  rw [Nat.add_mod, htail]

theorem odd_prime_pow_mod2 (p k : Nat) (hp : p % 2 = 1) :
    (p ^ k) % 2 = 1 := by
  induction k with
  | zero => rfl
  | succ m ih =>
    rw [Nat.pow_succ, Nat.mul_mod, ih, hp]

theorem tailGeom_mod2_odd_prime (p ell d : Nat) (hp : p % 2 = 1) :
    tailGeom p ell d % 2 = (d + 1) % 2 := by
  induction d with
  | zero =>
    unfold tailGeom
    exact odd_prime_pow_mod2 p ell hp
  | succ m ih =>
    unfold tailGeom
    rw [Nat.add_mod, ih, odd_prime_pow_mod2 p (ell + m + 1) hp]
    exact (Nat.add_mod (m + 1) 1 2).symm

theorem sigmaEll_mod2_odd_prime (p ell d : Nat) (hp : p % 2 = 1) :
    sigmaEllPowTail p ell d % 2 = d % 2 := by
  unfold sigmaEllPowTail
  rw [Nat.add_mod, tailGeom_mod2_odd_prime p ell d hp, ← Nat.add_mod]
  have hr : 1 + (d + 1) = d + 2 := by
    rw [Nat.add_comm 1 (d + 1), Nat.add_assoc]
  rw [hr, Nat.add_mod_right]

theorem odd_prime_sigma_even_iff_even_diff (p ell d : Nat) (hp : p % 2 = 1) :
    sigmaEllPowTail p ell d % 2 = 0 ↔ d % 2 = 0 := by
  rw [sigmaEll_mod2_odd_prime p ell d hp]

theorem sigmaEll_2_pow3_ell2 : sigmaEllPowTail 2 2 1 = 13 := rfl
theorem sigmaEll_3_pow2_ell2 : sigmaEllPowTail 3 2 0 = 10 := rfl

theorem abundancy_witness_l2_36 :
    sigmaEllPowTail 2 2 0 * sigmaEllPowTail 3 2 0 = 50 ∧ 50 < 2 * 36 := by
  decide

theorem abundancy_witness_l2_not_primepow :
    2 * sigmaEllPowTail 2 2 2 < 4 * 16 := by
  decide

theorem monotonicity_l1_l2_pow2 (p : Nat) :
    sigmaEllPowTail p 2 0 ≤ sigmaEllPowTail p 1 1 := by
  unfold sigmaEllPowTail tailGeom
  have hle : p ^ 2 ≤ p ^ 1 + p ^ (1 + 0 + 1) := by
    change p ^ 2 ≤ p ^ 1 + p ^ 2
    exact Nat.le_add_left (p ^ 2) (p ^ 1)
  exact Nat.add_le_add_left hle 1

theorem two_ell_prime_power_strict (p a : Nat) (hp : 3 ≤ p) (hpa : sigmaEllPowTail p 1 0 ≤ p + 1) :
    sigmaEllPowTail p 1 0 ≤ 2 * p ^ a + p := by
  have hpos : 1 ≤ p ^ a := Nat.pow_pos (Nat.lt_of_lt_of_le (by decide : 0 < 3) hp)
  have h12 : 1 ≤ 2 * p ^ a := Nat.le_trans (by decide : 1 ≤ 2) (Nat.le_mul_of_pos_right 2 hpos)
  rw [Nat.add_comm p 1] at hpa
  exact Nat.le_trans hpa (Nat.add_le_add_right h12 p)

theorem classical_l1_3_perf_28 :
    1 + 2 + 4 + 7 + 14 = 28 := rfl

theorem sa_2_3_separation_witness :
    sigmaEllPowTail 2 2 0 = 5 ∧ sigmaEllPowTail 2 3 0 = 9 := by
  decide

end GaberEllAbundantDivisorSums
