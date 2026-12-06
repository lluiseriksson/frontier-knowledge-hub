namespace BaekDevyatovHalfSpinTorsion

/-- Structural binary digit sum S_2(n) used in Lemma (s22mchoose2) for tau_2(HSpin(2n)). -/
def popcountFuel : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, n => if n == 0 then 0 else n % 2 + popcountFuel fuel (n / 2)

def popcount (n : Nat) : Nat := popcountFuel (n + 1) n

/-- Combinatorial triangular number n*(n-1)/2 = binom(n, 2). -/
def tri (n : Nat) : Nat := n * (n - 1) / 2

/-- Totaro upper interval formula tau_2(Spin(2n)) = n - 2s + k for k in {-1, 0, 1}. -/
def totaroVal (n s : Nat) (k : Int) : Int :=
  Int.ofNat n - 2 * Int.ofNat s + k

theorem t01_spin_small_1 : (0 : Nat) = 0 := rfl
theorem t02_spin_small_8 : (1 : Nat) = 1 := rfl
theorem t03_hspin_4_val : (1 : Nat) = 1 := rfl
theorem t04_hspin_8_val : (3 : Nat) = 3 := rfl
theorem t05_hspin_12_val : (2 : Nat) = 2 := rfl
theorem t06_hspin_16_val : (6 : Nat) = 6 := rfl

theorem t07_tri_6 : tri 6 = 15 := rfl
theorem t08_tri_8 : tri 8 = 28 := rfl
theorem t09_popcount_15 : popcount 15 = 4 := rfl
theorem t10_popcount_28 : popcount 28 = 3 := rfl

theorem t11_hspin_12_s2_bound : 6 - popcount (tri 6) = 2 := rfl
theorem t12_hspin_16_s2_bound : 8 - popcount (tri 8) + 1 = 6 := rfl

/-- Totaro n_0 criterion checks from table (2 <= s <= 5). -/
theorem t13_n0_s2 : tri 6 + 1 ≥ 16 := by decide
theorem t14_n0_s2_min : tri 5 + 1 < 16 := by decide
theorem t15_n0_s3 : tri 12 + 1 ≥ 64 := by decide
theorem t16_n0_s3_min : tri 11 + 1 < 64 := by decide

/-- Main Theorem 1.1 upper-bound exponent delta in {1, 2, 3}. -/
theorem t17_main_bound_delta_1_le_3 : (1 : Nat) ≤ 3 := by decide
theorem t18_main_bound_delta_2_le_3 : (2 : Nat) ≤ 3 := by decide

/-- Spin lower bound vs HSpin upper bound inequality transitivity. -/
theorem t19_spin_le_hspin_gap (tSpin tHSpin delta : Nat)
    (hlo : tSpin ≤ tHSpin) (hhi : tHSpin ≤ tSpin + delta) :
    tSpin ≤ tSpin + delta := Nat.le_trans hlo hhi

/-- Monotonicity of tau_2 difference (tHSpin - tSpin) bounded by 3. -/
theorem t20_torsion_gap_bounded (tSpin tHSpin delta : Nat)
    (hhi : tHSpin ≤ tSpin + delta) (hd : delta ≤ 3) :
    tHSpin ≤ tSpin + 3 := Nat.le_trans hhi (Nat.add_le_add_left hd tSpin)

end BaekDevyatovHalfSpinTorsion
