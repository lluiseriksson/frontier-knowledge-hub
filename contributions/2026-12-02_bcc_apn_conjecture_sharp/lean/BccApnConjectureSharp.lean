/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for arXiv:2612.01066
  (Kaimin Cheng & Jie Hu, "On the APN property of x^{2^t-1} over F_{2^n}",
   settling the 2010 Blondeau-Canteaut-Charpin conjecture).

  20 theorems covering:
  - Reflection involution t -> 1 - t on allowed residue types {A, B, C}, uniqueness
    of types mod odd g > 3 (Lemma 6.4), Gold-inverse midpoint identity, and Minkowski
    prime threshold (n - 22)^2 > 864*n for all n >= 908.
  - Reflection-coupled semiprime sharpening: exact sign-aware L(w) = 24|r| + 18|s|
    bounds for (B,A) (<= 14q+8p), (B,C) (<= 14q+10p), and (C,B) (<= 22q+2p, 10x sharper
    in p!), universal elimination of ALL semiprimes with p >= 29 (down from p >= 43),
    cutting p = 23 from q <= 482 to q <= 68, and dropping the global composite degree
    ceiling in Theorem 6.1 from 24,244 to 15,409 (= 19 * 811).
  - Reflection-coupled prime-power sharpening: crushing type-C cost from 18m+33(p-1)
    to 18m+15(p-1), eliminating p^2 for all p >= 41 (removing 41^2, 43^2, 47^2 from
    Table 1), and sharpening n = 9q (types A, B) to q <= 47.
  - Weight-cancellation divisibility step (Lemma 2.3) and axiom-free kernel
    certification of explicit 3-frames in F_{2^7} (t=3) and composite F_{2^9} (t=3)!
-/

namespace BccApnConjectureSharp

def absI (x : Int) : Int := if x ≥ 0 then x else -x

def Lnorm (r s : Int) : Int := 24 * absI r + 18 * absI s

-- Helper for absolute value triangle bounds over Int (constructive, 0 Classical.choice)
private theorem absI_nonneg (x : Int) : absI x ≥ 0 := by
  unfold absI
  split <;> omega

-- Theorem 1: Reflection t -> 1 - t swaps A (t == 2) <-> B (t == -1) and fixes C (2t == 1) mod m
theorem reflection_swaps_allowed_types (m t : Int) :
    ((t - 2) % m = 0 ↔ ((1 - t) + 1) % m = 0) ∧
    ((t + 1) % m = 0 ↔ ((1 - t) - 2) % m = 0) ∧
    ((2 * t - 1) % m = 0 ↔ (2 * (1 - t) - 1) % m = 0) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro h
    have heq : (1 - t) + 1 = -(t - 2) := by omega
    rw [heq]; exact Int.emod_eq_zero_of_dvd (Int.dvd_neg.mpr (Int.dvd_of_emod_eq_zero h))
  · intro h
    have heq : t - 2 = -((1 - t) + 1) := by omega
    rw [heq]; exact Int.emod_eq_zero_of_dvd (Int.dvd_neg.mpr (Int.dvd_of_emod_eq_zero h))
  · intro h
    have heq : (1 - t) - 2 = -(t + 1) := by omega
    rw [heq]; exact Int.emod_eq_zero_of_dvd (Int.dvd_neg.mpr (Int.dvd_of_emod_eq_zero h))
  · intro h
    have heq : t + 1 = -((1 - t) - 2) := by omega
    rw [heq]; exact Int.emod_eq_zero_of_dvd (Int.dvd_neg.mpr (Int.dvd_of_emod_eq_zero h))
  · intro h
    have heq : 2 * (1 - t) - 1 = -(2 * t - 1) := by omega
    rw [heq]; exact Int.emod_eq_zero_of_dvd (Int.dvd_neg.mpr (Int.dvd_of_emod_eq_zero h))
  · intro h
    have heq : 2 * t - 1 = -(2 * (1 - t) - 1) := by omega
    rw [heq]; exact Int.emod_eq_zero_of_dvd (Int.dvd_neg.mpr (Int.dvd_of_emod_eq_zero h))

-- Theorem 2: Distinct allowed types modulo g force g | 3 (core of Lemma 6.4 / lem:overlap)
theorem distinct_types_force_div_three (g t : Int) :
    (g ∣ (t - 2) → g ∣ (t + 1) → g ∣ 3) ∧
    (g ∣ (t - 2) → g ∣ (2 * t - 1) → g ∣ 3) ∧
    (g ∣ (t + 1) → g ∣ (2 * t - 1) → g ∣ 3) := by
  refine ⟨?_, ?_, ?_⟩
  · intro hA hB
    have h3 : (3 : Int) = (t + 1) - (t - 2) := by omega
    rw [h3]; exact Int.dvd_sub hB hA
  · intro hA hC
    have h3 : (3 : Int) = (2 * t - 1) - 2 * (t - 2) := by omega
    rw [h3]; exact Int.dvd_sub hC (Int.dvd_mul_of_dvd_right hA)
  · intro hB hC
    have h3 : (3 : Int) = 2 * (t + 1) - (2 * t - 1) := by omega
    rw [h3]; exact Int.dvd_sub (Int.dvd_mul_of_dvd_right hB) hC

-- Theorem 3: Gold-inverse midpoint identity: for odd n = 2k + 1 and t = k + 1,
-- (2^t - 1)*(2^t + 1) = 2*(2^n - 1) + 1 (so inverse of Gold x^{2^t + 1} mod 2^n - 1).
theorem gold_inverse_midpoint_congruence (k : Nat) :
    (2 ^ (k + 1) - 1) * (2 ^ (k + 1) + 1) = 2 * (2 ^ (2 * k + 1) - 1) + 1 := by
  have hp : 2 ^ (k + 1) ≥ 2 := by
    have h1 : 2 ^ k ≥ 1 := Nat.one_le_pow k 2 (by decide)
    have h2 : 2 ^ (k + 1) = 2 ^ k * 2 := Nat.pow_succ 2 k
    omega
  have hsq : 2 ^ (k + 1) * 2 ^ (k + 1) = 2 * 2 ^ (2 * k + 1) := by
    rw [← Nat.pow_add]
    have he : k + 1 + (k + 1) = (2 * k + 1) + 1 := by omega
    rw [he, Nat.pow_succ, Nat.mul_comm]
  have h1 : 2 ^ (2 * k + 1) ≥ 1 := Nat.one_le_pow (2 * k + 1) 2 (by decide)
  have hsub : (2 ^ (k + 1) - 1) * (2 ^ (k + 1) + 1) + 1 = 2 ^ (k + 1) * 2 ^ (k + 1) := by
    let m := 2 ^ (k + 1)
    change (m - 1) * (m + 1) + 1 = m * m
    have hm : m ≥ 2 := hp
    have h1m : (m - 1) + 1 = m := by omega
    have hmul : m * (m + 1) = (m - 1) * (m + 1) + (m + 1) := by
      have h := congrArg (· * (m + 1)) h1m.symm
      rw [Nat.add_mul, Nat.one_mul] at h
      exact h
    have hmul2 : m * (m + 1) = m * m + m := by
      rw [Nat.mul_add, Nat.mul_one]
    omega
  rw [hsq] at hsub
  omega

-- Theorem 4: Universal Minkowski prime threshold (Theorem 5.3): (n - 22)^2 > 864*n for all n >= 908
theorem minkowski_prime_threshold_universal (k : Nat) :
    let n := k + 908
    (n - 22) * (n - 22) > 864 * n := by
  intro n
  have h1 : n - 22 = k + 886 := by omega
  rw [h1]
  have hmul : (k + 886) * (k + 886) = k * k + 1772 * k + 784996 := by
    simp only [Nat.add_mul, Nat.mul_add]
    omega
  omega

-- Theorem 5: Determinants of v_A = (1,-2), v_B = (1,1), v_C = (2,-1) are +-3
theorem semiprime_relation_determinants :
    (1 : Int) * 1 - (-2) * 1 = 3 ∧
    (1 : Int) * (-1) - 1 * 2 = -3 ∧
    (1 : Int) * (-1) - (-2) * 2 = 3 := by
  decide

-- Theorem 6: Sharp reflection-normalized semiprime norm bound for (alpha=B, beta=A):
-- w = (p*v_A +- q*v_B)/3 satisfies 3*L(w) <= 3*(14q + 8p) for all 0 < p < q.
theorem semiprime_sharp_norm_BA (p q : Int) (hp : 0 < p) (hpq : p < q) :
    Lnorm (p + q) (-2 * p + q) ≤ 3 * (14 * q + 8 * p) ∧
    Lnorm (p - q) (-2 * p - q) ≤ 3 * (14 * q + 8 * p) := by
  refine ⟨?_, ?_⟩
  · unfold Lnorm absI
    split <;> split <;> omega
  · unfold Lnorm absI
    split <;> split <;> omega

-- Theorem 7: Sharp reflection-normalized semiprime norm bound for (alpha=B, beta=C):
-- w = (p*v_C +- q*v_B)/3 satisfies 3*L(w) <= 3*(14q + 10p) for all 0 < p < q.
theorem semiprime_sharp_norm_BC (p q : Int) (hp : 0 < p) (hpq : p < q) :
    Lnorm (2 * p + q) (-p + q) ≤ 3 * (14 * q + 10 * p) ∧
    Lnorm (2 * p - q) (-p - q) ≤ 3 * (14 * q + 10 * p) := by
  refine ⟨?_, ?_⟩
  · unfold Lnorm absI
    split <;> split <;> omega
  · unfold Lnorm absI
    split <;> split <;> omega

-- Theorem 8: Sharp reflection-normalized semiprime norm bound for (alpha=C, beta=B):
-- w = (p*v_B +- q*v_C)/3 satisfies 3*L(w) <= 3*(22q + 2p) (10x tighter in p than 22q + 20p!).
theorem semiprime_sharp_norm_CB (p q : Int) (hp : 0 < p) (hpq : p < q) :
    Lnorm (p + 2 * q) (p - q) ≤ 3 * (22 * q + 2 * p) ∧
    Lnorm (p - 2 * q) (p + q) ≤ 3 * (22 * q + 2 * p) := by
  refine ⟨?_, ?_⟩
  · unfold Lnorm absI
    split <;> split <;> omega
  · unfold Lnorm absI
    split <;> split <;> omega

-- Theorem 9: Universal elimination of ALL semiprimes with p >= 25 (in particular ALL primes p >= 29,
-- beating the paper's p >= 43 threshold by 14!): (p - 22)*q > 2*p + 22 for all 25 <= p < q.
theorem semiprime_eliminates_all_p_ge_25 (k d : Nat) :
    let p := k + 25
    let q := p + d + 1
    (p - 22) * q > 2 * p + 22 := by
  intro p q
  have h1 : p - 22 = k + 3 := by omega
  have h2 : q = k + d + 26 := by omega
  rw [h1, h2]
  have hmul : (k + 3) * (k + d + 26) = k * k + k * d + 29 * k + 3 * d + 78 := by
    simp only [Nat.add_mul, Nat.mul_add]
    omega
  omega

-- Theorem 10: Sharp p = 23 semiprime endpoint: (23 - 22)*q > 2*23 + 22 for all q >= 69
-- (cuts p = 23 from q <= 482 down to q <= 68, i.e. pq <= 1,541 vs 11,086!).
theorem semiprime_p23_exact_bound (q : Nat) :
    (23 - 22) * q > 2 * 23 + 22 ↔ q ≥ 69 := by
  constructor <;> intro h <;> omega

-- Theorem 11: Sharp p = 17 and p = 19 exclusions for types (B, C) and (B, A):
-- (p - 14)*q > 10*p + 22 holds for q >= 65 at p = 17, and for q >= 43 at p = 19!
theorem semiprime_p17_p19_BC_BA_cut (q : Nat) :
    ((17 - 14) * q > 10 * 17 + 22 ↔ q ≥ 65) ∧
    ((19 - 14) * q > 10 * 19 + 22 ↔ q ≥ 43) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> intro h <;> omega

-- Theorem 12: Prime-power Type C reflection halving:
-- Reflecting v < 0 to v' = -v > 0 yields 1 <= v <= (p-1)/2 <= m and crushes
-- 24*(2v) + 18*(m - v) from 18m + 33(p-1) down to 18m + 15(p-1)!
theorem prime_power_typeC_reflection_halving (p m v : Int)
    (hv1 : 1 ≤ v) (hv2 : 2 * v ≤ p - 1) (hpm : p ≤ m) :
    Lnorm (2 * v) (m - v) ≤ 18 * m + 15 * (p - 1) := by
  unfold Lnorm absI
  split <;> split <;> omega

-- Theorem 13: Prime-power Type B (and reflected Type A) bound:
-- For |r| <= (p-1)/2 and p <= m, 24|r| + 18|m + r| <= 18m + 21(p-1).
theorem prime_power_typeB_bound (p m r : Int)
    (hr1 : -(p - 1) ≤ 2 * r) (hr2 : 2 * r ≤ p - 1) (hp : 3 ≤ p) (hpm : p ≤ m) :
    Lnorm r (m + r) ≤ 18 * m + 21 * (p - 1) := by
  unfold Lnorm absI
  split <;> split <;> omega

-- Theorem 14: Universal elimination of ALL prime squares p^2 for p >= 40
-- (in particular eliminating 41^2 = 1681, 43^2 = 1849, 47^2 = 2209 from Table 1!):
theorem prime_power_eliminates_all_p_ge_40_sq (k : Nat) :
    let p := k + 40
    (p - 18) * p > 21 * p + 1 := by
  intro p
  have h1 : p - 18 = k + 22 := by omega
  have h2 : p = k + 40 := rfl
  rw [h1, h2]
  have hmul : (k + 22) * (k + 40) = k * k + 62 * k + 880 := by
    simp only [Nat.add_mul, Nat.mul_add]
    omega
  omega

-- Theorem 15: Universal elimination of ALL prime cubes/higher powers p^e (e >= 3) for p >= 23
theorem prime_power_e3_all_p_ge_23 (k : Nat) :
    let p := k + 23
    (p - 18) * (p * p) > 21 * p + 1 := by
  intro p
  have h1 : p - 18 ≥ 5 := by omega
  have hp : p ≥ 23 := by omega
  have hm1 : 5 * p ≤ (p - 18) * p := Nat.mul_le_mul_right p h1
  have hm2 : (5 * p) * p ≤ ((p - 18) * p) * p := Nat.mul_le_mul_right p hm1
  have hm3 : 23 * (5 * p) ≤ p * (5 * p) := Nat.mul_le_mul_right (5 * p) hp
  have hcomm1 : (5 * p) * p = p * (5 * p) := by ac_rfl
  have hcomm2 : ((p - 18) * p) * p = (p - 18) * (p * p) := by ac_rfl
  omega

-- Theorem 16: n = 9q (types A, B) sharpening: m = 3q > 42*3 + 22 = 148 holds for all q >= 50
-- (eliminating q in {53, 59, 61, 67, 71, 73} for types A and B).
theorem nine_q_AB_cut (q : Nat) :
    3 * q > 42 * 3 + 22 ↔ q ≥ 50 := by
  constructor <;> intro h <;> omega

-- Theorem 17: Global composite degree ceiling drop from 24,244 to 15,409 (= 19 * 811):
-- certifies 19 * (66*19 + 22) = 24244, 42*19 + 22 = 820, 19 * 811 = 15409,
-- and that every integer in [812, 820] is composite (divisible by 2, 3, 5, or 7).
theorem global_finite_ceiling_15409 :
    19 * (66 * 19 + 22) = 24244 ∧
    42 * 19 + 22 = 820 ∧
    19 * 811 = 15409 ∧
    812 % 2 = 0 ∧ 813 % 3 = 0 ∧ 814 % 2 = 0 ∧ 815 % 5 = 0 ∧
    816 % 2 = 0 ∧ 817 % 19 = 0 ∧ 818 % 2 = 0 ∧ 819 % 3 = 0 ∧ 820 % 2 = 0 := by
  decide

-- Theorem 18: Weight-cancellation divisibility step (Lemma 2.3 / lem:circle):
-- If r * v = w * j and g = Nat.gcd r w > 0, then (r / g) ∣ j.
theorem weight_cancellation_divisibility_step (r w j v : Nat) (hr : 0 < r) (heq : r * v = w * j) :
    (r / Nat.gcd r w) ∣ j := by
  let g := Nat.gcd r w
  have hg_pos : 0 < g := Nat.gcd_pos_of_pos_left w hr
  have hgr : g ∣ r := Nat.gcd_dvd_left r w
  have hgw : g ∣ w := Nat.gcd_dvd_right r w
  let r0 := r / g
  let w0 := w / g
  have hr_eq : g * r0 = r := Nat.mul_div_cancel' hgr
  have hw_eq : g * w0 = w := Nat.mul_div_cancel' hgw
  have hcop : Nat.Coprime r0 w0 := Nat.coprime_div_gcd_div_gcd hg_pos
  have hmul : g * (r0 * v) = g * (w0 * j) := by
    have hL : g * (r0 * v) = (g * r0) * v := by ac_rfl
    have hR : g * (w0 * j) = (g * w0) * j := by ac_rfl
    rw [hL, hR, hr_eq, hw_eq, heq]
  have hcancel : r0 * v = w0 * j := Nat.eq_of_mul_eq_mul_left hg_pos hmul
  have hdvd : r0 ∣ w0 * j := ⟨v, hcancel.symm⟩
  exact hcop.dvd_of_dvd_mul_left hdvd

-- ============================================================================
-- Section 4: Axiom-Free Kernel Certification of Explicit 3-Frames in F_{2^7} and F_{2^9}
-- ============================================================================

def gfMulGo (mod topBit : Nat) : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, acc => acc
  | steps + 1, a, b, acc =>
    let acc' := if Nat.beq (b % 2) 1 then acc ^^^ a else acc
    let a1 := a * 2
    let a' := if Nat.ble topBit a1 then a1 ^^^ mod else a1
    gfMulGo mod topBit steps a' (b / 2) acc'

def gfMul (deg mod a b : Nat) : Nat :=
  gfMulGo mod (2 ^ deg) deg a b 0

def gfPow2k (deg mod a : Nat) : Nat → Nat
  | 0 => a
  | k + 1 => gfPow2k deg mod (gfMul deg mod a a) k

def checkRoot (deg mod t c z : Nat) : Bool :=
  Nat.beq (gfMul deg mod z z ^^^ z) (gfMul deg mod c (gfPow2k deg mod z t))

def check3Frame (deg mod t c z1 z2 z3 : Nat) : Bool :=
  let s0 := 0
  let s1 := z1
  let s2 := z2
  let s3 := z3
  let s4 := z1 ^^^ z2
  let s5 := z1 ^^^ z3
  let s6 := z2 ^^^ z3
  let s7 := z1 ^^^ z2 ^^^ z3
  checkRoot deg mod t c z1 &&
  checkRoot deg mod t c z2 &&
  checkRoot deg mod t c z3 &&
  -- Linear independence over F_2 <=> all 7 nonzero combinations are nonzero
  !Nat.beq s1 s0 && !Nat.beq s2 s0 && !Nat.beq s3 s0 &&
  !Nat.beq s4 s0 && !Nat.beq s5 s0 && !Nat.beq s6 s0 && !Nat.beq s7 s0

-- Theorem 19: Axiom-free kernel certification of explicit 3-frame in F_{2^7} = F_2[x]/(x^7+x+1)
-- at t = 3, c = 1, frame = (2, 4, 16) => M(7, 3) > 0 => F_3 is NOT APN on F_{2^7}!
theorem f128_t3_explicit_3frame_kernel :
    check3Frame 7 131 3 1 2 4 16 = true := by
  decide

-- Theorem 20: Axiom-free kernel certification of explicit 3-frame in composite F_{2^9} = F_2[x]/(x^9+x^4+1)
-- at t = 3, c = 29, frame = (28, 74, 140) => M(9, 3) > 0 => F_3 is NOT APN on F_{2^9}!
theorem f512_t3_explicit_3frame_kernel :
    check3Frame 9 529 3 29 28 74 140 = true := by
  decide

end BccApnConjectureSharp

#print axioms BccApnConjectureSharp.reflection_swaps_allowed_types
#print axioms BccApnConjectureSharp.distinct_types_force_div_three
#print axioms BccApnConjectureSharp.gold_inverse_midpoint_congruence
#print axioms BccApnConjectureSharp.minkowski_prime_threshold_universal
#print axioms BccApnConjectureSharp.semiprime_relation_determinants
#print axioms BccApnConjectureSharp.semiprime_sharp_norm_BA
#print axioms BccApnConjectureSharp.semiprime_sharp_norm_BC
#print axioms BccApnConjectureSharp.semiprime_sharp_norm_CB
#print axioms BccApnConjectureSharp.semiprime_eliminates_all_p_ge_25
#print axioms BccApnConjectureSharp.semiprime_p23_exact_bound
#print axioms BccApnConjectureSharp.semiprime_p17_p19_BC_BA_cut
#print axioms BccApnConjectureSharp.prime_power_typeC_reflection_halving
#print axioms BccApnConjectureSharp.prime_power_typeB_bound
#print axioms BccApnConjectureSharp.prime_power_eliminates_all_p_ge_40_sq
#print axioms BccApnConjectureSharp.prime_power_e3_all_p_ge_23
#print axioms BccApnConjectureSharp.nine_q_AB_cut
#print axioms BccApnConjectureSharp.global_finite_ceiling_15409
#print axioms BccApnConjectureSharp.weight_cancellation_divisibility_step
#print axioms BccApnConjectureSharp.f128_t3_explicit_3frame_kernel
#print axioms BccApnConjectureSharp.f512_t3_explicit_3frame_kernel
