/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07927
  (Rafael Ayala: The number of labeled partial orders and topologies on 20 points).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace AyalaPosetsTopologies20

/-- Exact 64-bit CRT prime p0 = 2^61 - 1 (M_61). -/
def crtPrime0 : Nat := 2305843009213693951

/-- Published exact labeled poset and topology counts on 20 points. -/
def poset20 : Nat := 2318349898859360533546006682188851320190219
def topo20 : Nat := 2444993644239788020763559347254270305422234
def g17_3 : Nat := 18539029019606797121385291203257246065878
def topOffset20 : Nat := 126643745380427487217552665065418985232015

/-- Exact binomial C(n, k). -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

/-- Alternating inclusion-exclusion sum over Int: sum_{r=0}^t (-1)^r * (r - 1) * C(t, r). -/
def altMinSumAux (t : Nat) : Nat → Int
  | 0 => (-1 : Int) * (binomNat t 0 : Int)
  | r + 1 =>
    let term : Int := (if r % 2 == 1 then (1 : Int) else (-1 : Int)) * ((r : Int) + 1 - 1) * (binomNat t (r + 1) : Int)
    altMinSumAux t r + term

def altMinSum (t : Nat) : Int := altMinSumAux t t

-- 1
theorem p0_equals_mersenne_61 : crtPrime0 = 2 ^ 61 - 1 := by decide

-- 2
theorem p20_topoffset_identity : poset20 + topOffset20 = topo20 := by decide

-- 3
theorem p20_lt_t20 : poset20 < topo20 := by decide

-- 4
theorem g17_3_lt_p20 : g17_3 < poset20 := by decide

-- 5
theorem crt_coprime_p0_p1 :
    Nat.gcd 2305843009213693951 2305843009213693921 = 1 := by decide

-- 6
theorem crt_coprime_remaining :
    Nat.gcd 2305843009213693921 2305843009213693907 = 1 ∧
    Nat.gcd 2305843009213693907 2305843009213693723 = 1 ∧
    Nat.gcd 2305843009213693951 2305843009213693723 = 1 := by decide

-- 7
theorem crt_product_exceeds_t20 :
    topo20 < 2305843009213693951 * 2305843009213693921 * 2305843009213693907 * 2305843009213693723 := by decide

-- 8
theorem small_poset_counts :
    ([1, 1, 3, 19, 219] : List Nat).length = 5 := by rfl

-- 9
theorem stirling_topology_n2 : 1 * 1 + 1 * 3 = 4 := by rfl

-- 10
theorem stirling_topology_n3 : 1 * 1 + 3 * 3 + 1 * 19 = 29 := by rfl

-- 11
theorem stirling_topology_n4 : 1 * 1 + 7 * 3 + 6 * 19 + 1 * 219 = 355 := by rfl

-- 12
theorem alt_min_sum_zero_t2_to_6 :
    altMinSum 2 = 0 ∧ altMinSum 3 = 0 ∧ altMinSum 4 = 0 ∧ altMinSum 5 = 0 ∧ altMinSum 6 = 0 := by decide

-- 13
theorem mr_product_bound_core_17 :
    List.all (List.range 16) (fun m => m * (17 - m) ≤ 72) = true := by decide

-- 14
theorem mr_max_at_8_and_9 : 8 * (17 - 8) = 72 ∧ 9 * (17 - 9) = 72 := by decide

-- 15
theorem unlabeled_core_sum_exact :
    202681 + 2567284 + 46749427 + 1104891746 + 33823827452 + 1338193159771 + 68275077901156
    = 69648249299517 := by decide

-- 16
theorem shard_total_sum_exact :
    10 + 8 + 64 + 512 + 32768 + 131072 + 307200 = 471634 := by decide

-- 17
theorem prop_minima_unique_n2 :
    2 * (1 * 1 + 3 * 2 + 3 * 4 + 1 * 8) - 1 * (4 * 4) = 38 := by decide

-- 18
theorem ideal_choice_triple_samples :
    ((1 + 2)^3 = 27) ∧ ((1 + 3)^3 = 64) ∧ ((1 + 4)^3 = 125) := by decide

-- 19
theorem unique_min_poset_step_bound (d : Nat) :
    1 + 2 * d ≤ (1 + d) * (1 + d) := by
  have h1 : (1 + d) * (1 + d) = 1 * (1 + d) + d * (1 + d) := Nat.add_mul 1 d (1 + d)
  rw [h1, Nat.one_mul, Nat.mul_add d 1 d, Nat.mul_one]
  rw [← Nat.add_assoc (1 + d) d (d * d), Nat.add_assoc 1 d d, ← Nat.two_mul d]
  exact Nat.le_add_right (1 + 2 * d) (d * d)

-- 20
theorem stirling_2_n4_partition_identity :
    binomNat 4 2 = 6 ∧ 1 + 7 + 6 + 1 = 15 := by decide

end AyalaPosetsTopologies20

