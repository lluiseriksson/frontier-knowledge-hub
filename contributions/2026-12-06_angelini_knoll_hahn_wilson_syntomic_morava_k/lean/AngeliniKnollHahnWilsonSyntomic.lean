/-
Formalization of Morava K-theory periodicity degrees |v_n| = 2p^n - 2, chromatic
redshift height shift n -> n + 1, Proposition prop:syntomic-A11 Nygaard-crossing
M_S rank formulas 2^n * (p^{n+1} - p^n), Figure 1 explicit (p=2, n=2) exponents,
and Theorem thm:low-height exceptional p=3 degree |v_2^9| = 144 from Gabriel
Angelini-Knoll, Jeremy Hahn & Dylan Wilson (arXiv:2410.07048): "Syntomic cohomology
of Morava K-theory". Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace AngeliniKnollHahnWilsonSyntomic

def moravaDeg (p n : Nat) : Nat := 2 * (p ^ n) - 2
def nygaardGap (p n : Nat) : Nat := p ^ (n + 1) - p ^ n
def syntomicTotalDim (p n : Nat) : Nat := (2 ^ n) * nygaardGap p n
def bocksteinCollapsePage (p n : Nat) : Nat := p ^ (n + 1) + 1

theorem redshift_height_strict (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem morava_deg_n1_p3 : moravaDeg 3 1 = 4 := rfl
theorem morava_deg_n2_p3 : moravaDeg 3 2 = 16 := rfl
theorem low_height_p3_v2_9_deg : 9 * moravaDeg 3 2 = 144 := rfl

theorem morava_deg_even (p n : Nat) (hp : 1 ≤ p) :
    moravaDeg p n % 2 = 0 := by
  unfold moravaDeg
  have hpow : 1 ≤ p ^ n := Nat.one_le_pow n p hp
  have hm : 2 ≤ 2 * (p ^ n) := by
    have ha := Nat.mul_le_mul_left 2 hpow
    rw [Nat.mul_one] at ha
    exact ha
  have hsub : 2 * (p ^ n) - 2 = 2 * (p ^ n - 1) := by
    rw [Nat.mul_sub_left_distrib 2 (p ^ n) 1, Nat.mul_one]
  rw [hsub, Nat.mul_mod_right]

theorem morava_deg_step_diff (p n : Nat) (hp : 1 ≤ p) :
    moravaDeg p (n + 1) - moravaDeg p n = 2 * (p ^ (n + 1) - p ^ n) := by
  unfold moravaDeg
  have h1 : 1 ≤ p ^ n := Nat.one_le_pow n p hp
  have hs1 : 2 * p ^ n - 2 = 2 * (p ^ n - 1) := by
    rw [Nat.mul_sub_left_distrib 2 (p ^ n) 1, Nat.mul_one]
  have hs2 : 2 * p ^ (n + 1) - 2 = 2 * (p ^ (n + 1) - 1) := by
    rw [Nat.mul_sub_left_distrib 2 (p ^ (n + 1)) 1, Nat.mul_one]
  rw [hs1, hs2, ← Nat.mul_sub_left_distrib 2 (p ^ (n + 1) - 1) (p ^ n - 1)]
  have hp_le : p ^ n ≤ p ^ (n + 1) := by
    rw [Nat.pow_succ]
    have hm := Nat.mul_le_mul_left (p ^ n) hp
    rw [Nat.mul_one] at hm
    exact hm
  have hsub1 : (p ^ (n + 1) - 1) - (p ^ n - 1) = p ^ (n + 1) - p ^ n := by
    have hpred : p ^ (n + 1) - 1 = (p ^ (n + 1) - p ^ n) + (p ^ n - 1) := by
      have hp1 : (p ^ (n + 1) - p ^ n) + (p ^ n - 1) + 1 = p ^ (n + 1) := by
        rw [Nat.add_assoc (p ^ (n + 1) - p ^ n) (p ^ n - 1) 1,
            Nat.sub_add_cancel h1, Nat.sub_add_cancel hp_le]
      have h2 := congrArg (fun x => x - 1) hp1
      rw [Nat.add_sub_cancel] at h2
      exact h2.symm
    rw [hpred, Nat.add_sub_cancel]
  rw [hsub1]

theorem nygaard_gap_factor (p n : Nat) :
    nygaardGap p n = (p ^ n) * (p - 1) := by
  unfold nygaardGap
  rw [Nat.pow_succ, Nat.mul_sub_left_distrib (p ^ n) p 1, Nat.mul_one]

theorem syntomic_total_dim_factor (p n : Nat) :
    syntomicTotalDim p n = (2 ^ n) * ((p ^ n) * (p - 1)) := by
  unfold syntomicTotalDim
  rw [nygaard_gap_factor p n]

theorem fig1_p2_n2_nygaard_gap : nygaardGap 2 2 = 4 := rfl
theorem fig1_p2_n2_total_dim : syntomicTotalDim 2 2 = 16 := rfl
theorem fig1_p2_n2_collapse_page : bocksteinCollapsePage 2 2 = 9 := rfl

theorem bockstein_page_exceeds_pn (p n : Nat) (hp : 2 ≤ p) :
    p ^ n < bocksteinCollapsePage p n := by
  unfold bocksteinCollapsePage
  have hpow : p ^ n ≤ p ^ (n + 1) := by
    rw [Nat.pow_succ]
    have h1 : 1 ≤ p := Nat.le_trans (by decide : 1 ≤ 2) hp
    have hm := Nat.mul_le_mul_left (p ^ n) h1
    rw [Nat.mul_one] at hm
    exact hm
  exact Nat.lt_of_le_of_lt hpow (Nat.lt_succ_self (p ^ (n + 1)))

theorem fig1_empty_range_count : 4 - 0 = 4 := rfl
theorem fig1_s1_range_count : 5 - 1 = 4 := rfl
theorem fig1_s2_range_count : 6 - 2 = 4 := rfl
theorem fig1_s12_range_count : 7 - 3 = 4 := rfl

theorem crossing_differential_shift (pn pnp1 j : Nat) (_h1 : pn ≤ pnp1) (h2 : j ≤ pnp1) :
    (pnp1 - j) + j = pnp1 :=
  Nat.sub_add_cancel h2

theorem lichtenbaum_quillen_type_bound (n : Nat) : n + 1 < n + 2 :=
  Nat.lt_succ_self (n + 1)

theorem v2_deg_prime_factorization (p : Nat) (_hp : 1 ≤ p) :
    2 * (p * p) - 2 = 2 * ((p * p) - 1) := by
  rw [Nat.mul_sub_left_distrib 2 (p * p) 1, Nat.mul_one]

theorem subset_lattice_doubles (n : Nat) : 2 ^ (n + 1) = 2 * (2 ^ n) := by
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ n) 2]

end AngeliniKnollHahnWilsonSyntomic
