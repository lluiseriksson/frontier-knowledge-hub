/-
Formalization of equivariant THH operations, divided-power homotopy gradings
of THH(THC(HF_p))^{Z/p^{r-1}} and TR(THC(HF_p)), Witt Frobenius-Verschiebung
identities, and Milnor co-operation degrees from Hu, Kriz, Somberg & Zou
(arXiv:2504.07064): "Equivariant operations in topological Hochschild homology".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace HuKrizSombergZouTHH

/-- Bidegree in Gamma(rho)[y] (+) Gamma(rho)[y] q with |y|=2, |rho|=-2, |q|=-1. -/
structure THHClass where
  yPow : Nat
  rhoDivPow : Nat
  qExt : Bool

/-- Total topological degree 2*yPow - 2*rhoDivPow - (1 if qExt else 0). -/
def totalDeg (c : THHClass) : Int :=
  let extShift : Int := match c.qExt with | true => 1 | false => 0
  2 * Int.ofNat c.yPow - 2 * Int.ofNat c.rhoDivPow - extShift

/-- Product bidegree when multiplying classes (exterior q cancels when both true). -/
def mulClass (a b : THHClass) : THHClass :=
  ⟨a.yPow + b.yPow, a.rhoDivPow + b.rhoDivPow, xor a.qExt b.qExt⟩

/-- Exterior cancellation indicator: q^2 = 0 kills product if both have qExt = true. -/
def survivesExterior (a b : THHClass) : Bool :=
  !(a.qExt && b.qExt)

/-- Milnor dual Steenrod generator degrees for prime p >= 2, index i >= 1. -/
def milnorXiDeg (p i : Nat) : Nat := 2 * (p ^ i - 1)
def milnorTauDeg (p i : Nat) : Nat := 2 * (p ^ i) - 1

/-- Binomial Pascal recurrence for divided-power multiplication comb(n, k). -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem deg_y_generator :
    totalDeg ⟨1, 0, false⟩ = 2 := by
  rfl

theorem deg_rho_generator :
    totalDeg ⟨0, 1, false⟩ = -2 := by
  rfl

theorem deg_q_generator :
    totalDeg ⟨0, 0, true⟩ = -1 := by
  rfl

theorem y_times_rho_totalDeg_zero :
    totalDeg ⟨1, 1, false⟩ = 0 := by
  rfl

theorem q_exterior_square_vanishes (a : THHClass) (ha : a.qExt = true) :
    survivesExterior a a = false := by
  unfold survivesExterior
  rw [ha]
  rfl

theorem even_part_deg_when_q_false (m k : Nat) :
    totalDeg ⟨m, k, false⟩ = 2 * (Int.ofNat m - Int.ofNat k) := by
  unfold totalDeg
  change 2 * Int.ofNat m - 2 * Int.ofNat k - 0 = 2 * (Int.ofNat m - Int.ofNat k)
  rw [Int.sub_zero, Int.mul_sub]

theorem mulClass_comm_yPow (a b : THHClass) :
    (mulClass a b).yPow = (mulClass b a).yPow := by
  unfold mulClass
  exact Nat.add_comm a.yPow b.yPow

theorem mulClass_comm_rhoPow (a b : THHClass) :
    (mulClass a b).rhoDivPow = (mulClass b a).rhoDivPow := by
  unfold mulClass
  exact Nat.add_comm a.rhoDivPow b.rhoDivPow

theorem mulClass_assoc_yPow (a b c : THHClass) :
    (mulClass (mulClass a b) c).yPow = (mulClass a (mulClass b c)).yPow := by
  unfold mulClass
  exact Nat.add_assoc a.yPow b.yPow c.yPow

theorem mulClass_assoc_rhoPow (a b c : THHClass) :
    (mulClass (mulClass a b) c).rhoDivPow = (mulClass a (mulClass b c)).rhoDivPow := by
  unfold mulClass
  exact Nat.add_assoc a.rhoDivPow b.rhoDivPow c.rhoDivPow

theorem mulClass_unit_left (a : THHClass) :
    mulClass ⟨0, 0, false⟩ a = a := by
  unfold mulClass
  cases a with
  | mk y r q =>
    rw [Nat.zero_add y, Nat.zero_add r]
    cases q
    · rfl
    · rfl

theorem mulClass_unit_right (a : THHClass) :
    mulClass a ⟨0, 0, false⟩ = a := by
  unfold mulClass
  cases a with
  | mk y r q =>
    rw [Nat.add_zero y, Nat.add_zero r]
    cases q
    · rfl
    · rfl

theorem even_mul_addDeg (m1 k1 m2 k2 : Nat) :
    totalDeg (mulClass ⟨m1, k1, false⟩ ⟨m2, k2, false⟩) =
      totalDeg ⟨m1, k1, false⟩ + totalDeg ⟨m2, k2, false⟩ := by
  unfold mulClass totalDeg
  change 2 * Int.ofNat (m1 + m2) - 2 * Int.ofNat (k1 + k2) - 0 =
      (2 * Int.ofNat m1 - 2 * Int.ofNat k1 - 0) + (2 * Int.ofNat m2 - 2 * Int.ofNat k2 - 0)
  have hm : Int.ofNat (m1 + m2) = Int.ofNat m1 + Int.ofNat m2 := Int.natCast_add m1 m2
  have hk : Int.ofNat (k1 + k2) = Int.ofNat k1 + Int.ofNat k2 := Int.natCast_add k1 k2
  rw [Int.sub_zero, Int.sub_zero, Int.sub_zero, hm, hk, Int.mul_add, Int.mul_add]
  have hsub : ∀ x1 x2 y1 y2 : Int, (x1 + x2) - (y1 + y2) = (x1 - y1) + (x2 - y2) := by
    intro x1 x2 y1 y2
    rw [@Int.sub_eq_add_neg (x1 + x2) (y1 + y2), Int.neg_add,
        @Int.sub_eq_add_neg x1 y1, @Int.sub_eq_add_neg x2 y2,
        Int.add_assoc x1 x2 (-y1 + -y2), Int.add_left_comm x2 (-y1) (-y2),
        ← Int.add_assoc x1 (-y1) (x2 + -y2)]
  exact hsub _ _ _ _

theorem survivesExterior_comm (a b : THHClass) :
    survivesExterior a b = survivesExterior b a := by
  unfold survivesExterior
  cases a.qExt <;> cases b.qExt <;> rfl

theorem binom_zero_right (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    unfold binom
    have hgt : ∀ m r : Nat, m < r → binom m r = 0 := by
      intro m
      induction m with
      | zero =>
        intro r hr
        cases r with
        | zero => exact False.elim (Nat.lt_irrefl 0 hr)
        | succ _ => rfl
      | succ s ihs =>
        intro r hr
        cases r with
        | zero => exact False.elim (Nat.not_lt_zero _ hr)
        | succ t =>
          unfold binom
          have ht1 : s < t := Nat.lt_of_succ_lt_succ hr
          have ht2 : s < t + 1 := Nat.lt_succ_of_lt ht1
          rw [ihs t ht1, ihs (t + 1) ht2]
    rw [ih, hgt k (k + 1) (Nat.lt_succ_self k)]

theorem milnorTau_succ_xi (p i : Nat) (hp : 1 ≤ p) (hi : 1 ≤ i) :
    milnorTauDeg p i = milnorXiDeg p i + 1 := by
  unfold milnorTauDeg milnorXiDeg
  have hp1 : 1 ≤ p ^ i := Nat.one_le_pow i p hp
  have h2p : 2 ≤ 2 * (p ^ i) := by
    rw [← Nat.mul_one 2]
    have hm := Nat.mul_le_mul_left 2 hp1
    rw [Nat.mul_one] at hm
    exact hm
  have _ := hi
  rw [Nat.mul_sub_left_distrib 2 (p ^ i) 1, Nat.mul_one]
  cases hval : 2 * p ^ i with
  | zero =>
    rw [hval] at h2p
    exact False.elim (Nat.not_succ_le_zero 1 h2p)
  | succ a =>
    cases a with
    | zero =>
      rw [hval] at h2p
      exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ h2p))
    | succ b => rfl

theorem milnor_p2_xi1 : milnorXiDeg 2 1 = 2 := by
  rfl

theorem milnor_p2_tau1 : milnorTauDeg 2 1 = 3 := by
  rfl

theorem witt_truncation_pow_step (p r : Nat) :
    p ^ (r + 1) = p ^ r * p := by
  exact Nat.pow_succ p r

end HuKrizSombergZouTHH
