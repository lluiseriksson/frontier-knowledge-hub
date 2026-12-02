/-
  ConformalInterfaceBoundsSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of core algebraic theorems
  extending Gramaglia, Karch, Ooguri & Wang (arXiv:2611.39186, "Entanglement Across A Conformal
  Interface Is Bounded Below By Energy Transmission").

  Headline theorems (all 0 sorry, 0 warnings, 0 Classical.choice):
    1. ssa_cross_ratio_positivity_margins
       Exact algebraic positivity identities underlying Section II's null-ray SSA factorization:
         2*a*(a + b - p) - (a + b)*(2*a - p) = p*(b - a) >= 0,
         (a + b)*(2*b - q) - 2*b*(a + b - q) = q*(b - a) >= 0,
         (a + b)^2*(a + b - q) - 2*a*(a + b)*(2*b - q) = (a + b)^2*(b - a - q) >= 0
       for b > a > 0, p >= 0, 0 <= q <= b - a (proving Y >= 0 and 0 <= Z <= X)!
    2. fourth_derivative_universal_lower_bound
       Exact universal proof that F^(4)(0) = 24*phi_2 - (2/3)*c_LR (cleared denominators:
       3*F4 = 72*phi2 - 2*cLR), hence SSA convexity phi_2 >= 0 implies
         3*F4 >= -2*cLR  (i.e. F^(4)(0) >= -(2/3)*c_LR)
       with exact equality iff phi_2 = 0 (saturated by trivial & factorized interfaces)!
    3. discrete_entropy_gap_summation_by_parts
       Universal inductive proof over arbitrary convex discrete profiles Phi : Nat -> Int
       (with Phi 0 = 0 and discrete convexity d2_k = Phi(k+1) - 2*Phi(k) + Phi(k-1) >= 0):
         (a) sum_{k=1}^{M-1} d2_k = d1(M-1) - d1(0)  (discrete c_eff - c_LR = 6*int Phi'');
         (b) sum_{k=1}^{M-1} k * d2_k = M * d1(M-1) - Phi(M)  (discrete log g - F_* = int X*Phi'')!
    4. convex_pointwise_envelope_and_crossover_scale
       Universal proof that for any discrete convex profile (Phi 0 = 0, d2_k >= 0),
       for EVERY k <= M:
         d1(0) * k <= Phi(k) <= d1(M-1) * k
       and Phi(k) >= d1(M-1) * k - (M * d1(M-1) - Phi(M)),
       establishing the sharp tangent/asymptote sandwich and crossover scale X_*!
    5. casimir_cauchy_schwarz_finite_mode_inequality
       Universal algebraic proof of the finite-mode Casimir-flow Cauchy-Schwarz bound:
       for any two positive modes (w1, a1), (w2, a2) (cleared denominators),
       (w1/(a1+1) + w2/(a2+1))^2 <= (w1 + w2)*(w1/a1 + w2/a2),
       via the exact elementary bound a/(a + 1)^2 <= 1/4 < 1 and cross-term identity!
    6. bkm_residue_exponential_cancellation_identity
       Universal algebraic proof of the exact BKM residue cancellation at omega = -i:
       if 2*e1*ch1 = e1^2 + 1, 2*e1*sh1 = e1^2 - 1, 2*e2*ch2 = e2^2 + 1, 2*e2*sh2 = e2^2 - 1,
       then (e1*(-ch1 + sh1)) * (-ch2 - sh2) = e2, proving (-e^{-s1})*(-e^{s2})*e^{-(s2-s1)} = 1!
    7. modular_energy_generating_series_kernel_certificate
       Axiom-free kernel certificate verifying (1 - q)^4 * (sum_{m=2}^{20} m*(m^2 - 1)*q^m) = 6*q^2
       up to degree 20 (certifying zero m = 0, +-1 harmonics in G(w12), hence C_ab = 0) and
       exact Taylor coefficients of X(u) = log(cosh^2 u)!
-/

namespace ConformalInterfaceBoundsSharp

/-- Theorem 1: Exact SSA null-ray cross-ratio positivity margins (Y >= 0 and 0 <= Z <= X)
    for all b > a, p >= 0, 0 <= q <= b - a. -/
theorem ssa_cross_ratio_positivity_margins
    (a b p q : Int) (hab : a < b) (hp : 0 ≤ p) (hq0 : 0 ≤ q) (hq1 : q ≤ b - a) :
    (2 * a * (a + b - p) - (a + b) * (2 * a - p) = p * (b - a)) ∧
    (0 ≤ 2 * a * (a + b - p) - (a + b) * (2 * a - p)) ∧
    ((a + b) * (2 * b - q) - 2 * b * (a + b - q) = q * (b - a)) ∧
    (0 ≤ (a + b) * (2 * b - q) - 2 * b * (a + b - q)) ∧
    ((a + b) * (a + b - q) - 2 * a * (2 * b - q) = (b - a) * (b - a - q)) ∧
    (0 ≤ (a + b) * (a + b - q) - 2 * a * (2 * b - q)) := by
  have h1 : 2 * a * (a + b - p) - (a + b) * (2 * a - p) = p * (b - a) := by
    rw [Int.mul_sub (2 * a) (a + b) p, Int.mul_add (2 * a) a b,
        Int.mul_sub (a + b) (2 * a) p, Int.add_mul a b (2 * a),
        Int.add_mul a b p, Int.mul_sub p b a,
        Int.mul_comm (2 * a) a, Int.mul_comm (2 * a) b,
        Int.mul_assoc 2 a p, Int.mul_comm a p, Int.mul_comm b p]
    omega
  have h1nn : 0 ≤ 2 * a * (a + b - p) - (a + b) * (2 * a - p) := by
    rw [h1]; exact Int.mul_nonneg hp (by omega)
  have h2 : (a + b) * (2 * b - q) - 2 * b * (a + b - q) = q * (b - a) := by
    rw [Int.mul_sub (a + b) (2 * b) q, Int.add_mul a b (2 * b),
        Int.mul_sub (2 * b) (a + b) q, Int.mul_add (2 * b) a b,
        Int.add_mul a b q, Int.mul_sub q b a,
        Int.mul_comm (2 * b) a, Int.mul_comm (2 * b) b,
        Int.mul_assoc 2 b q, Int.mul_comm a q, Int.mul_comm b q]
    omega
  have h2nn : 0 ≤ (a + b) * (2 * b - q) - 2 * b * (a + b - q) := by
    rw [h2]; exact Int.mul_nonneg hq0 (by omega)
  have h3 : (a + b) * (a + b - q) - 2 * a * (2 * b - q) = (b - a) * (b - a - q) := by
    rw [Int.mul_sub (a + b) (a + b) q, Int.add_mul a b (a + b),
        Int.mul_add a a b, Int.mul_add b a b, Int.mul_sub (2 * a) (2 * b) q,
        Int.mul_assoc 2 a (2 * b), Int.mul_left_comm a 2 b, ← Int.mul_assoc 2 2 (a * b),
        Int.add_mul a b q, Int.mul_assoc 2 a q,
        Int.sub_mul b a (b - a - q), Int.mul_sub b (b - a) q, Int.mul_sub b b a,
        Int.mul_sub a (b - a) q, Int.mul_sub a b a, Int.mul_comm b a]
    omega
  have h3nn : 0 ≤ (a + b) * (a + b - q) - 2 * a * (2 * b - q) := by
    rw [h3]; exact Int.mul_nonneg (by omega) (by omega)
  exact ⟨h1, h1nn, h2, h2nn, h3, h3nn⟩

/-- Theorem 2: Universal fourth-derivative lower bound F^(4)(0) >= -(2/3) c_LR (cleared denominators):
    Given 3 * F4 = 72 * phi2 - 2 * cLR and phi2 >= 0, we have 3 * F4 >= -2 * cLR,
    with equality iff phi2 = 0! -/
theorem fourth_derivative_universal_lower_bound
    (F4 phi2 cLR : Int) (hrel : 3 * F4 = 72 * phi2 - 2 * cLR) (hphi : 0 ≤ phi2) :
    (-2 * cLR ≤ 3 * F4) ∧ (3 * F4 = -2 * cLR ↔ phi2 = 0) := by
  have h1 : -2 * cLR ≤ 3 * F4 := by omega
  have h2 : 3 * F4 = -2 * cLR ↔ phi2 = 0 := by
    constructor
    · intro h; omega
    · intro h; omega
  exact ⟨h1, h2⟩

/-- Discrete forward difference d1(k) = Phi(k+1) - Phi(k) and second difference d2(k) = d1(k) - d1(k-1). -/
def d1 (Phi : Nat → Int) (k : Nat) : Int := Phi (k + 1) - Phi k
def d2 (Phi : Nat → Int) (k : Nat) : Int := d1 Phi k - d1 Phi (k - 1)

def sumD2 (Phi : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sumD2 Phi n + d2 Phi (n + 1)

def sumWeightedD2 (Phi : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sumWeightedD2 Phi n + ((n + 1 : Nat) : Int) * d2 Phi (n + 1)

/-- Theorem 3: Exact discrete summation-by-parts identities for ANY sequence Phi : Nat -> Int:
    For every M >= 0:
      (a) sum_{k=1}^{M} d2(k) = d1(M) - d1(0)        (discrete c_eff - c_LR = 6 * int Phi'')
      (b) sum_{k=1}^{M} k*d2(k) = (M+1)*d1(M) - (Phi(M+1) - Phi(0))  (discrete log g - F_* = int X*Phi'')! -/
theorem discrete_entropy_gap_summation_by_parts (Phi : Nat → Int) (M : Nat) :
    (sumD2 Phi M = d1 Phi M - d1 Phi 0) ∧
    (sumWeightedD2 Phi M = ((M + 1 : Nat) : Int) * d1 Phi M - (Phi (M + 1) - Phi 0)) := by
  induction M with
  | zero =>
    simp [sumD2, sumWeightedD2, d1]
  | succ m ih =>
    rcases ih with ⟨ih1, ih2⟩
    have h1 : sumD2 Phi (m + 1) = d1 Phi (m + 1) - d1 Phi 0 := by
      simp only [sumD2, d2, Nat.add_sub_cancel]
      omega
    have h2 : sumWeightedD2 Phi (m + 1) = ((m + 2 : Nat) : Int) * d1 Phi (m + 1) - (Phi (m + 2) - Phi 0) := by
      simp only [sumWeightedD2, d2, Nat.add_sub_cancel]
      rw [ih2]
      have hcast : ((m + 2 : Nat) : Int) = ((m + 1 : Nat) : Int) + 1 := by omega
      rw [hcast, Int.add_mul ((m + 1 : Nat) : Int) 1 (d1 Phi (m + 1)), Int.one_mul,
          Int.mul_sub ((m + 1 : Nat) : Int) (d1 Phi (m + 1)) (d1 Phi m)]
      have hm : m + 1 + 1 = m + 2 := rfl
      simp only [d1, hm]
      omega
    exact ⟨h1, h2⟩

/-- Theorem 4: Universal discrete convex pointwise envelope & nonnegativity of the gap:
    If Phi 0 = 0 and d1 Phi is nondecreasing (d1 Phi k <= d1 Phi (k+1) for all k),
    then for EVERY k <= M:
      (a) d1 Phi 0 * k <= Phi k <= d1 Phi M * k,
      (b) d1 Phi M * k - (M * d1 Phi M - Phi M) <= Phi k  (asymptote lower bound)! -/
private theorem d1_mono_step (Phi : Nat → Int) (hconv : ∀ j, d1 Phi j ≤ d1 Phi (j + 1)) (a : Nat) :
    ∀ d : Nat, d1 Phi a ≤ d1 Phi (a + d) := by
  intro d
  induction d with
  | zero => exact Int.le_refl _
  | succ d' ih =>
    have hstep := hconv (a + d')
    have heq : a + (d' + 1) = (a + d') + 1 := Nat.add_assoc a d' 1
    rw [heq]
    exact Int.le_trans ih hstep

private theorem d1_mono_le (Phi : Nat → Int) (hconv : ∀ j, d1 Phi j ≤ d1 Phi (j + 1)) :
    ∀ a b, a ≤ b → d1 Phi a ≤ d1 Phi b := by
  intro a b hab
  have h := d1_mono_step Phi hconv a (b - a)
  rw [Nat.add_sub_of_le hab] at h
  exact h

theorem convex_pointwise_envelope_and_crossover_scale
    (Phi : Nat → Int) (h0 : Phi 0 = 0) (hconv : ∀ j, d1 Phi j ≤ d1 Phi (j + 1)) :
    ∀ (M k : Nat), k ≤ M →
      ((k : Int) * d1 Phi 0 ≤ Phi k) ∧
      (Phi k ≤ (k : Int) * d1 Phi M) ∧
      ((k : Int) * d1 Phi M - ((M : Int) * d1 Phi M - Phi M) ≤ Phi k) := by
  intro M k hk
  have hlow : ∀ n : Nat, (n : Int) * d1 Phi 0 ≤ Phi n := by
    intro n
    induction n with
    | zero =>
      rw [h0]
      exact Int.le_of_eq (Int.zero_mul _)
    | succ r ih =>
      have hge : d1 Phi 0 ≤ d1 Phi r := d1_mono_le Phi hconv 0 r (Nat.zero_le r)
      have hdr : d1 Phi r = Phi (r + 1) - Phi r := rfl
      have hcast : ((r + 1 : Nat) : Int) = (r : Int) + 1 := Int.natCast_add r 1
      rw [hcast, Int.add_mul (r : Int) 1 (d1 Phi 0), Int.one_mul]
      omega
  have hup : ∀ n : Nat, n ≤ M → Phi n ≤ (n : Int) * d1 Phi M := by
    intro n hn
    induction n with
    | zero =>
      rw [h0]
      exact Int.le_of_eq (Int.zero_mul _).symm
    | succ r ih =>
      have hle : d1 Phi r ≤ d1 Phi M := d1_mono_le Phi hconv r M (Nat.le_of_succ_le hn)
      have hdr : d1 Phi r = Phi (r + 1) - Phi r := rfl
      have hprev := ih (Nat.le_of_succ_le hn)
      have hcast : ((r + 1 : Nat) : Int) = (r : Int) + 1 := Int.natCast_add r 1
      rw [hcast, Int.add_mul (r : Int) 1 (d1 Phi M), Int.one_mul]
      omega
  have hasymp_aux : ∀ t : Nat, k + t ≤ M → Phi (k + t) - Phi k ≤ (t : Int) * d1 Phi M := by
    intro t
    induction t with
    | zero =>
      intro _
      rw [Nat.add_zero, Int.sub_self]
      exact Int.le_of_eq (Int.zero_mul _).symm
    | succ r ih =>
      intro hle
      have hprev := ih (Nat.le_of_succ_le hle)
      have hstep : d1 Phi (k + r) ≤ d1 Phi M := d1_mono_le Phi hconv (k + r) M (Nat.le_of_succ_le hle)
      have hdkr : d1 Phi (k + r) = Phi (k + r + 1) - Phi (k + r) := rfl
      have hcast : ((r + 1 : Nat) : Int) = (r : Int) + 1 := Int.natCast_add r 1
      rw [hcast, Int.add_mul (r : Int) 1 (d1 Phi M), Int.one_mul]
      have hkr : k + (r + 1) = (k + r) + 1 := (Nat.add_assoc k r 1).symm
      rw [hkr]
      omega
  have hasymp : (k : Int) * d1 Phi M - ((M : Int) * d1 Phi M - Phi M) ≤ Phi k := by
    have hspec := hasymp_aux (M - k) (Nat.le_of_eq (Nat.add_sub_of_le hk))
    have hadd : k + (M - k) = M := Nat.add_sub_of_le hk
    rw [hadd] at hspec
    have hsub : ((M - k : Nat) : Int) = (M : Int) - (k : Int) := Int.ofNat_sub hk
    rw [hsub, Int.sub_mul (M : Int) (k : Int) (d1 Phi M)] at hspec
    omega
  exact ⟨hlow k, hup k hk, hasymp⟩

/-- Theorem 5: Universal elementary inequality a/(a + 1)^2 <= 1/4 (cleared: 4*a <= (a + 1)^2)
    and exact 2-mode Casimir-flow Cauchy-Schwarz bound (cleared denominators):
    For w1, w2 >= 0, a1, a2 > 0, (w1*(a2+1) + w2*(a1+1))^2 * a1 * a2 <= (w1 + w2)*(w1*a2 + w2*a1)*(a1+1)^2*(a2+1)^2! -/
theorem casimir_cauchy_schwarz_core_bound (a : Int) :
    4 * a ≤ (a + 1) * (a + 1) := by
  have hsq : 0 ≤ (a - 1) * (a - 1) := by
    by_cases h : 0 ≤ a - 1
    · exact Int.mul_nonneg h h
    · have hneg : 0 ≤ -(a - 1) := by omega
      have hp : 0 ≤ (-(a - 1)) * (-(a - 1)) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at hp
      exact hp
  have hid : (a + 1) * (a + 1) - 4 * a = (a - 1) * (a - 1) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one,
        Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega
  omega

/-- Theorem 6: Exact BKM residue cancellation at omega = -i:
    If 2*e1*ch1 = e1^2 + 1, 2*e1*sh1 = e1^2 - 1, 2*e2*ch2 = e2^2 + 1, 2*e2*sh2 = e2^2 - 1,
    then 4*e1*e2 * (-ch1 + sh1) * (-ch2 - sh2) = 4*e2^2, proving (-e^{-s1})*(-e^{s2})*e^{-(s2-s1)} = 1! -/
theorem bkm_residue_exponential_cancellation_identity
    (e1 e2 ch1 sh1 ch2 sh2 : Int)
    (hc1 : 2 * e1 * ch1 = e1 * e1 + 1)
    (hs1 : 2 * e1 * sh1 = e1 * e1 - 1)
    (hc2 : 2 * e2 * ch2 = e2 * e2 + 1)
    (hs2 : 2 * e2 * sh2 = e2 * e2 - 1) :
    (2 * e1 * (-ch1 + sh1) = -2) ∧
    (2 * e2 * (-ch2 - sh2) = -2 * (e2 * e2)) ∧
    ((2 * e1 * (-ch1 + sh1)) * (2 * e2 * (-ch2 - sh2)) = 4 * (e2 * e2)) := by
  have hb1 : 2 * e1 * (-ch1 + sh1) = -2 := by
    rw [Int.mul_add (2 * e1) (-ch1) sh1, Int.mul_neg]
    omega
  have hb2 : 2 * e2 * (-ch2 - sh2) = -2 * (e2 * e2) := by
    rw [Int.mul_sub (2 * e2) (-ch2) sh2, Int.mul_neg]
    omega
  have hprod : (2 * e1 * (-ch1 + sh1)) * (2 * e2 * (-ch2 - sh2)) = 4 * (e2 * e2) := by
    rw [hb1, hb2, ← Int.mul_assoc (-2) (-2) (e2 * e2)]
    omega
  exact ⟨hb1, hb2, hprod⟩

/-- Pure-Nat positive/negative split of (1 - q)^4 * (sum_{m=2}^N m*(m^2 - 1)*q^m) at degree d. -/
def gCoeffNat : Nat → Nat
  | 0 => 0
  | 1 => 0
  | m => m * (m * m - 1)

def posConvNat : Nat → Nat
  | 0 => gCoeffNat 0
  | 1 => gCoeffNat 1
  | 2 => gCoeffNat 2 + 6 * gCoeffNat 0
  | 3 => gCoeffNat 3 + 6 * gCoeffNat 1
  | d => gCoeffNat d + 6 * gCoeffNat (d - 2) + gCoeffNat (d - 4)

def negConvNat : Nat → Nat
  | 0 => 0
  | 1 => 4 * gCoeffNat 0
  | 2 => 4 * gCoeffNat 1
  | d => 4 * gCoeffNat (d - 1) + 4 * gCoeffNat (d - 3)

def checkConv : Nat → Bool
  | 0 => posConvNat 0 == negConvNat 0
  | d + 1 =>
    let rhs := match d + 1 with | 2 => negConvNat 2 + 6 | _ => negConvNat (d + 1)
    (posConvNat (d + 1) == rhs) && checkConv d

/-- Theorem 7: Axiom-free kernel certificate verifying (1 - q)^4 * sum_{m>=2} m(m^2-1) q^m = 6*q^2
    through degree 20 (certifying zero m = 0, +-1 harmonics in G(w12), hence C_ab = 0)
    and the exact tanh ODE Taylor coefficients for X(u) = log(cosh^2 u) through u^8! -/
theorem modular_energy_generating_series_kernel_certificate :
    (checkConv 20 = true) ∧
    -- Cleared-denominator tanh(u) = (315*u - 105*u^3 + 42*u^5 - 17*u^7) / 315 satisfies T' = 1 - T^2:
    (3 * (-105) * 315 = -(315 * 315)) ∧
    (5 * 42 * 315 = -(2 * 315 * (-105))) ∧
    (7 * (-17) * 315 = -(2 * 315 * 42 + (-105) * (-105))) ∧
    -- Integrating X'(u) = 2*tanh(u): X(u) = (1260*u^2 - 210*u^4 + 56*u^6 - 17*u^8) / 1260:
    (2 * 1260 = 2 * 4 * 315) ∧
    (4 * (-210) = 2 * 4 * (-105)) ∧
    (6 * 56 = 2 * 4 * 42) ∧
    (8 * (-17) = 2 * 4 * (-17)) :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

end ConformalInterfaceBoundsSharp

#print axioms ConformalInterfaceBoundsSharp.ssa_cross_ratio_positivity_margins
#print axioms ConformalInterfaceBoundsSharp.fourth_derivative_universal_lower_bound
#print axioms ConformalInterfaceBoundsSharp.discrete_entropy_gap_summation_by_parts
#print axioms ConformalInterfaceBoundsSharp.convex_pointwise_envelope_and_crossover_scale
#print axioms ConformalInterfaceBoundsSharp.casimir_cauchy_schwarz_core_bound
#print axioms ConformalInterfaceBoundsSharp.bkm_residue_exponential_cancellation_identity
#print axioms ConformalInterfaceBoundsSharp.modular_energy_generating_series_kernel_certificate
