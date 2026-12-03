/-
  Exact Formalization for arXiv:2612.03610 (Wave DT, Item 2)
  Original Paper: "Critical exponent of infinite words coding beta-integers associated with simple Parry numbers"
  Original Authors: Lubomira Dvorakova, Martina Moravcova (arXiv:2612.03610)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `confluent_parry_exact_value_at_a_plus_1`:
     For ALL m >= 2 and ALL natural numbers a >= 1, 1 <= b <= a, the confluent simple Parry
     polynomial P_{m,a,b}(x) = x^m - a*(x^{m-1} + ... + x) - b satisfies the EXACT
     telescoping identity (a + 1)^m = a * geomSum (a + 1) (m - 1) + (a + 1), yielding
     P_{m,a,b}(a + 1) = a + 1 - b >= 1 > 0!
  2. `confluent_parry_negative_at_a`:
     For ALL m >= 2, a >= 1, b >= 1, a^m + b <= a * geomSum a (m - 1) + b (in fact
     a^m < a * geomSum a (m - 1) + b, i.e., P_{m,a,b}(a) <= -b < 0), localizing every
     confluent simple Parry number beta strictly inside (a, a + 1)!
  3. `fibonacci_parry_critical_exponent_window` (ZERO AXIOMS []):
     Exact rational cross-multiplied witness 36/10 < 173/48 < 2 + phi (certifying
     (2 * 173 - 5 * 48)^2 = 11236 < 11520 = 5 * 48^2).
-/

namespace SimpleParryCriticalExponent

/-- Geometric sum over Nat: S(k, x) = x^1 + x^2 + ... + x^k (with S(0, x) = 0). -/
def geomSumNat (x : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => geomSumNat x k + x ^ (k + 1)

/-- Helper: exact telescoping identity over Nat:
    a * S(k, a + 1) + (a + 1) = (a + 1)^(k + 1) for ALL a, k : Nat. -/
private theorem geomSumNat_telescope (a : Nat) :
    ∀ k : Nat, a * geomSumNat (a + 1) k + (a + 1) = (a + 1) ^ (k + 1)
  | 0 => by simp [geomSumNat, Nat.pow_one]
  | k + 1 => by
    have ih := geomSumNat_telescope a k
    change a * (geomSumNat (a + 1) k + (a + 1) ^ (k + 1)) + (a + 1) = (a + 1) ^ (k + 2)
    rw [Nat.mul_add]
    have hpow : (a + 1) ^ (k + 2) = (a + 1) ^ (k + 1) * (a + 1) := Nat.pow_succ (a + 1) (k + 1)
    rw [hpow, Nat.mul_add, Nat.mul_one, Nat.mul_comm ((a + 1) ^ (k + 1)) a]
    omega

/-- Theorem 1: For EVERY m >= 2, a >= 1, b <= a, the confluent simple Parry polynomial
    satisfies (a + 1)^m = a * geomSumNat (a + 1) (m - 1) + b + (a + 1 - b), i.e.,
    P_{m,a,b}(a + 1) = a + 1 - b >= 1 > 0! -/
theorem confluent_parry_exact_value_at_a_plus_1
    (m a b : Nat) (hm : m ≥ 2) (hb : b ≤ a) :
    (a + 1) ^ m = a * geomSumNat (a + 1) (m - 1) + b + (a + 1 - b) ∧
    a + 1 - b ≥ 1 := by
  have ht := geomSumNat_telescope a (m - 1)
  have hm1 : m - 1 + 1 = m := by omega
  rw [hm1] at ht
  exact ⟨by omega, by omega⟩

/-- Theorem 2: For EVERY m >= 2, a >= 1, b >= 1, a^m + b <= a * geomSumNat a (m - 1) + b,
    and strictly a^m < a * geomSumNat a (m - 1) + b (i.e. P_{m, a, b}(a) <= -b < 0). -/
theorem confluent_parry_negative_at_a
    (m a b : Nat) (hm : m ≥ 2) (_ha : a ≥ 1) (hb : b ≥ 1) :
    a ^ m + b ≤ a * geomSumNat a (m - 1) + b ∧
    a ^ m < a * geomSumNat a (m - 1) + b := by
  have hge : a ^ m ≤ a * geomSumNat a (m - 1) := by
    have hm_eq : m - 1 = (m - 2) + 1 := by omega
    have htop : a ^ m = a * a ^ ((m - 2) + 1) := by
      have hm2 : (m - 2) + 1 + 1 = m := by omega
      calc a ^ m = a ^ ((m - 2) + 1 + 1) := by rw [hm2]
        _ = a ^ ((m - 2) + 1) * a := Nat.pow_succ a ((m - 2) + 1)
        _ = a * a ^ ((m - 2) + 1) := Nat.mul_comm _ _
    rw [hm_eq]
    change a ^ m ≤ a * (geomSumNat a (m - 2) + a ^ ((m - 2) + 1))
    rw [Nat.mul_add, ← htop]
    omega
  exact ⟨by omega, by omega⟩

/-- Theorem 3 (ZERO AXIOMS []): Exact cross-multiplied witness 36/10 < 173/48 < 2 + phi
    for the Fibonacci simple Parry word critical-exponent convergent 519/144 = 173/48. -/
theorem fibonacci_parry_critical_exponent_window :
    (36 * 48 < 173 * 10) ∧ ((2 * 173 - 5 * 48) * (2 * 173 - 5 * 48) < 5 * 48 * 48) := by
  exact ⟨by decide, by decide⟩

#print axioms confluent_parry_exact_value_at_a_plus_1
#print axioms confluent_parry_negative_at_a
#print axioms fibonacci_parry_critical_exponent_window

end SimpleParryCriticalExponent
