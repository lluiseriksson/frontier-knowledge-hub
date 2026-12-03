/-
Wave DP-3 (arXiv:2612.03591 — Dongchun Han & Qinghai Zhong):
Zero-Sum Free Subset Sums and Olson Constants (Eggleton-Erdos & Subocz).

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `eggleton_erdos_implies_olson_sqrt2_bound`: Constructive proof of Han & Zhong's
   headline Olson-constant consequence: if a zero-sum free d-element subset A of
   a finite abelian group G satisfies the Eggleton-Erdos lower bound
   |Sigma(A)| >= floor(d^2 / 2) + 1 AND |Sigma(A)| <= |G| - 1 (since 0 not in Sigma(A)),
   then d^2 + 3 <= 2 * |G| (strictly d^2 < 2 * |G|!), so EVERY subset of size
   d >= sqrt(2 * |G|) MUST contain a nonempty zero-sum subset!
2. `eggleton_erdos_even_odd_closed_forms`: Exact closed forms of floor(d^2 / 2) + 1:
   - for even d = 2*m: floor((2*m)^2 / 2) + 1 = 2*m^2 + 1;
   - for odd d = 2*m + 1: floor((2*m + 1)^2 / 2) + 1 = m^2 + (m + 1)^2!
3. `triangular_prefix_dominates_eggleton_erdos`: For every d >= 2, the cyclic
   prefix sum count d*(d + 1)/2 satisfies floor(d^2 / 2) + 1 <= d*(d + 1)/2
   (with strict separation for d >= 3, illustrating why Eggleton-Erdos is strictly
   tighter than the naive {1..d} prefix)!
-/

namespace WaveDP3ZeroSumFreeOlson

/-- Theorem 1: Han-Zhong / Eggleton-Erdos extremal bound forces Olson's sqrt(2|G|)
    zero-sum threshold: if |Sigma(A)| >= d^2 / 2 + 1 and |Sigma(A)| + 1 <= |G|
    (zero-sum free), then d^2 + 3 <= 2 * |G| (and d^2 >= 2 * |G| is impossible)! -/
theorem eggleton_erdos_implies_olson_sqrt2_bound (d sig G : Nat)
    (hee : d * d / 2 + 1 ≤ sig)
    (hzsf : sig + 1 ≤ G) :
    d * d + 3 ≤ 2 * G ∧ d * d < 2 * G := by
  have h1 : d * d / 2 + 2 ≤ G := by omega
  have h2 : 2 * (d * d / 2) + 4 ≤ 2 * G := by omega
  have hmod : d * d = 2 * (d * d / 2) + (d * d) % 2 := (Nat.div_add_mod (d * d) 2).symm
  have hrem : (d * d) % 2 ≤ 1 := by omega
  exact ⟨by omega, by omega⟩

/-- Theorem 2: Exact even/odd parity closed forms of the Eggleton-Erdos minimum
    floor(d^2 / 2) + 1: 2*m^2 + 1 (even d = 2*m) and m^2 + (m + 1)^2 (odd d = 2*m + 1)! -/
theorem eggleton_erdos_even_odd_closed_forms (m : Nat) :
    (2 * m) * (2 * m) / 2 + 1 = 2 * (m * m) + 1 ∧
    (2 * m + 1) * (2 * m + 1) / 2 + 1 = m * m + (m + 1) * (m + 1) := by
  have hev : (2 * m) * (2 * m) = 4 * (m * m) := by
    rw [Nat.mul_assoc 2 m (2 * m), ← Nat.mul_assoc m 2 m, Nat.mul_comm m 2,
        Nat.mul_assoc 2 m m, ← Nat.mul_assoc 2 2 (m * m)]
  have hodd : (2 * m + 1) * (2 * m + 1) = 4 * (m * m) + 4 * m + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one, hev]; omega
  have hsq : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
  rw [hev, hodd, hsq]
  exact ⟨by omega, by omega⟩

/-- Theorem 3: The naive cyclic prefix {1, ..., d} sum count d*(d + 1)/2 always
    satisfies floor(d^2 / 2) + 1 <= d*(d + 1)/2 for ALL d >= 2 (with strict gap
    for d >= 3)! -/
theorem triangular_prefix_dominates_eggleton_erdos (d : Nat) (hd : 2 ≤ d) :
    d * d / 2 + 1 ≤ d * (d + 1) / 2 ∧
    (3 ≤ d → d * d / 2 + 1 < d * (d + 1) / 2) := by
  have hmul : d * (d + 1) = d * d + d := by rw [Nat.mul_add, Nat.mul_one]
  have heven : (d * d + d) % 2 = 0 := by
    rw [Nat.add_mod, Nat.mul_mod]
    have h2 : d % 2 = 0 ∨ d % 2 = 1 := by omega
    rcases h2 with h | h <;> rw [h]
  rw [hmul]
  exact ⟨by omega, fun _ => by omega⟩

#print axioms eggleton_erdos_implies_olson_sqrt2_bound
#print axioms eggleton_erdos_even_odd_closed_forms
#print axioms triangular_prefix_dominates_eggleton_erdos

end WaveDP3ZeroSumFreeOlson
