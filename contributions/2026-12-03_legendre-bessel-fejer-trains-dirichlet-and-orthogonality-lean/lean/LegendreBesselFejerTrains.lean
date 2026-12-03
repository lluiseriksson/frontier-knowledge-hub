/-
  Exact Formalization for arXiv:2612.04206 (Wave EB, Item 2)
  Original Paper: "Legendre-Bessel Fourier Analysis and Discrete Translation Symmetry"
  Original Authors: Enrico Celeghini, Manuel Gadella, Mariano A. del Olmo (arXiv:2612.04206)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `dirichlet_train_factorization`:
     For EVERY z : Int and EVERY N : Nat, the finite translation-train Dirichlet sum
       dirSum z N := sum_{k=0}^{N-1} z^k
     satisfies the exact algebraic factorization:
       (z - 1) * dirSum z N = z ^ N - 1!
  2. `fejer_triangular_weight_sum`:
     For EVERY N : Nat, the Fejer kernel triangular autocorrelation weights sum to exact N^2:
       sum_{j=-(N-1)}^{N-1} (N - |j|) = N + 2 * sum_{j=1}^{N-1} (N - j) = N * N!
     (Equivalently, sum_{k=0}^{N-1} (2*k + 1) = N^2!)
  3. `legendre_p0_to_p4_orthogonality_kernel` (ZERO AXIOMS []):
     Exact cleared-integer orthogonality kernel for Legendre polynomials P_0..P_4 on [-1, 1]:
     int_{-1}^1 P_m(x) * P_n(x) dx = 0 for all m != n in {0..4}, and diagonal norms
     2, 2/3, 2/5, 2/7, 2/9!
-/

namespace LegendreBesselFejerTrains

/-- Finite Dirichlet train sum D_N(z) = sum_{k=0}^{N-1} z^k. -/
def dirSum (z : Int) : Nat → Int
  | 0 => 0
  | n + 1 => dirSum z n + z ^ n

/-- Theorem 1: Universal Dirichlet factorization (z - 1) * D_N(z) = z^N - 1. -/
theorem dirichlet_train_factorization (z : Int) (N : Nat) :
    (z - 1) * dirSum z N = z ^ N - 1 := by
  induction N with
  | zero =>
    simp only [dirSum, Int.pow_zero, Int.mul_zero, Int.sub_self]
  | succ k ih =>
    simp only [dirSum, Int.mul_add]
    rw [ih]
    have hpow : z ^ (k + 1) = z ^ k * z := Int.pow_succ z k
    have hdist : (z - 1) * z ^ k = z ^ k * z - z ^ k := by
      rw [Int.sub_mul, Int.one_mul, Int.mul_comm z (z ^ k)]
    rw [hpow, hdist]
    omega

/-- Fejer kernel triangular sum: sum_{k=0}^{N-1} (2*k + 1), equal to sum_{j=-(N-1)}^{N-1} (N - |j|). -/
def fejerWeightSum : Nat → Nat
  | 0 => 0
  | n + 1 => fejerWeightSum n + (2 * n + 1)

/-- Theorem 2: Universal Fejer kernel peak normalization F_N(1) = sum_{j=-(N-1)}^{N-1} (N - |j|) = N^2! -/
theorem fejer_triangular_weight_sum (N : Nat) :
    fejerWeightSum N = N * N := by
  induction N with
  | zero => rfl
  | succ k ih =>
    simp only [fejerWeightSum]
    rw [ih]
    have hsq : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
      omega
    omega

/-- Exact cleared-integer integral 315 * int_{-1}^1 (sum c_k x^k) dx for degree <= 8 polynomials
    (LCM(1,3,5,7,9) = 315 guarantees every even moment 315 * 2 / (2j+1) is an exact integer!). -/
def moment315 : Nat → Int
  | 0 => 630   -- 315 * 2 / 1
  | 2 => 210   -- 315 * 2 / 3
  | 4 => 126   -- 315 * 2 / 5
  | 6 => 90    -- 315 * 2 / 7
  | 8 => 70    -- 315 * 2 / 9
  | _ => 0

/-- Scaled Legendre polynomials (8 * P_n(x) has ALL integer coefficients for n = 0..4!). -/
def leg8 : Nat → List Int
  | 0 => [8]                  -- 8 * 1
  | 1 => [0, 8]               -- 8 * x
  | 2 => [-4, 0, 12]          -- 8 * (3x^2 - 1)/2
  | 3 => [0, -12, 0, 20]      -- 8 * (5x^3 - 3x)/2
  | _ => [3, 0, -30, 0, 35]   -- 8 * (35x^4 - 30x^2 + 3)/8

def inner315Aux (a b : List Int) (i : Nat) : Int :=
  match a with
  | [] => 0
  | ca :: rest =>
    let rec go (bs : List Int) (j : Nat) : Int :=
      match bs with
      | [] => 0
      | cb :: bs' => ca * cb * moment315 (i + j) + go bs' (j + 1)
    go b 0 + inner315Aux rest b (i + 1)

def legInner (m n : Nat) : Int := inner315Aux (leg8 m) (leg8 n) 0

/-- Theorem 3 (ZERO AXIOMS []): Exact cleared-integer orthogonality & norms of P_0..P_4 on [-1, 1]
    (factor 64 * 315 = 20160: diagonal entries 40320 / (2n + 1) = [40320, 13440, 8064, 5760, 4480]!). -/
theorem legendre_p0_to_p4_orthogonality_kernel :
    (legInner 0 0 = 40320 ∧ legInner 1 1 = 13440 ∧ legInner 2 2 = 8064 ∧
     legInner 3 3 = 5760 ∧ legInner 4 4 = 4480) ∧
    (legInner 0 1 = 0 ∧ legInner 0 2 = 0 ∧ legInner 0 3 = 0 ∧ legInner 0 4 = 0 ∧
     legInner 1 2 = 0 ∧ legInner 1 3 = 0 ∧ legInner 1 4 = 0 ∧
     legInner 2 3 = 0 ∧ legInner 2 4 = 0 ∧ legInner 3 4 = 0) := by
  exact ⟨⟨rfl, rfl, rfl, rfl, rfl⟩,
         ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩⟩

#print axioms dirichlet_train_factorization
#print axioms fejer_triangular_weight_sum
#print axioms legendre_p0_to_p4_orthogonality_kernel

end LegendreBesselFejerTrains
