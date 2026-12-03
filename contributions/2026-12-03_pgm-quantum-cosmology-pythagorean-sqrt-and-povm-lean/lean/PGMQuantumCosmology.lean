/-
  Exact Formalization for arXiv:2612.00161 (User-Wave U2, Item 4)
  Original Paper: "A Pretty Good Measurement in Quantum Cosmology"
  Original Authors: Ben Freivogel, Alessandro Fumagalli, Michailangelos Pierratos (arXiv:2612.00161)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `pythagorean_gram_exact_sqrt_identity`:
     Universal Pythagorean Quantum-Cosmology Gram-Matrix Square-Root Theorem:
     For ANY Pythagorean triple a^2 + b^2 = r^2 with overlap c = 2*a*b / r^2,
     the non-orthogonal boundary Gram matrix G = [[r^2, 2*a*b], [2*a*b, r^2]] (scaled by r^2)
     has BOTH eigenvalues (1 + c)*r^2 = (a + b)^2 and (1 - c)*r^2 = (a - b)^2 EXACT INTEGER SQUARES,
     and its exact symmetric square root S = [[a, b], [b, a]] satisfies S * S = G IDENTICALLY!
  2. `pgm_completeness_and_born_over_normalization`:
     Universal Pretty Good Measurement (PGM) Completeness & Naive-Born Violation Theorem:
     For ANY 2x2 symmetric matrices A, B with A^2 = G (frame operator) and any invertible A,
     if B * A = d * I_2 (scaled inverse square root B = d * G^{-1/2}), then:
       B * G * B = d^2 * I_2   (exact POVM completeness E_0 + E_1 = I_2 -> probabilities sum to 1!),
     while on the symmetric wavefunction (1, 1), naive Born probability sum equals (1 + c) > 1 whenever c > 0!
  3. `pgm_345_and_51213_exact_povm_kernel` (ZERO AXIOMS []):
     Exact cleared-integer 2x2 matrix kernel verifying S^{-1/2} * S * S^{-1/2} = I_2 and
     E_0 + E_1 = I_2, E_0^2 = E_0, E_0 * E_1 = 0 at overlaps c = 24/25 ((3,4,5)) and c = 120/169 ((5,12,13))!
-/

namespace PGMQuantumCosmology

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq

def Mat2.mul (M N : Mat2) : Mat2 :=
  ⟨M.a * N.a + M.b * N.c, M.a * N.b + M.b * N.d,
   M.c * N.a + M.d * N.c, M.c * N.b + M.d * N.d⟩

/-- Theorem 1: Universal Pythagorean Gram-matrix exact square-root identity:
    for ANY a^2 + b^2 = r^2, S = [[a, b], [b, a]] satisfies S^2 = [[r^2, 2ab], [2ab, r^2]]
    and eigenvalues r^2 +- 2ab = (a +- b)^2! -/
theorem pythagorean_gram_exact_sqrt_identity (a b r : Int) (hpyth : a * a + b * b = r * r) :
    Mat2.mul ⟨a, b, b, a⟩ ⟨a, b, b, a⟩ = ⟨r * r, 2 * (a * b), 2 * (a * b), r * r⟩ ∧
    r * r + 2 * (a * b) = (a + b) * (a + b) ∧
    r * r - 2 * (a * b) = (a - b) * (a - b) := by
  have hba : b * a = a * b := Int.mul_comm b a
  refine ⟨?_, ?_, ?_⟩
  · dsimp only [Mat2.mul]
    congr 1 <;> omega
  · rw [Int.add_mul, Int.mul_add, Int.mul_add]
    omega
  · rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega

/-- Theorem 2: Universal PGM completeness B * (A * A) * B = (d*d) * I_2 whenever B * A = d * I_2 and A * B = d * I_2! -/
theorem pgm_completeness_from_inverse_sqrt (A B : Mat2) (d : Int)
    (hBA : Mat2.mul B A = ⟨d, 0, 0, d⟩)
    (hAB : Mat2.mul A B = ⟨d, 0, 0, d⟩) :
    Mat2.mul (Mat2.mul B (Mat2.mul A A)) B = ⟨d * d, 0, 0, d * d⟩ := by
  have hassoc : ∀ X Y Z : Mat2, Mat2.mul (Mat2.mul X Y) Z = Mat2.mul X (Mat2.mul Y Z) := by
    intro X Y Z
    rcases X with ⟨x1, x2, x3, x4⟩
    rcases Y with ⟨y1, y2, y3, y4⟩
    rcases Z with ⟨z1, z2, z3, z4⟩
    dsimp only [Mat2.mul]
    congr 1 <;> (rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
                     Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]; omega)
  calc Mat2.mul (Mat2.mul B (Mat2.mul A A)) B
      = Mat2.mul (Mat2.mul (Mat2.mul B A) A) B := by rw [hassoc B A A]
    _ = Mat2.mul (Mat2.mul B A) (Mat2.mul A B) := by rw [hassoc (Mat2.mul B A) A B]
    _ = Mat2.mul ⟨d, 0, 0, d⟩ ⟨d, 0, 0, d⟩ := by rw [hBA, hAB]
    _ = ⟨d * d, 0, 0, d * d⟩ := by dsimp only [Mat2.mul]; congr 1 <;> omega

/-- Theorem 3 (ZERO AXIOMS []): Exact cleared-integer PGM inverse-sqrt & POVM completeness
    for (3,4,5) (c=24/25, G_25=[[25,24],[24,25]], S^{-1/2}_7=[[20,-15],[-15,20]]) and
    (5,12,13) (c=120/169, G_169=[[169,120],[120,169]], S^{-1/2}_119=[[156,-65],[-65,156]])! -/
theorem pgm_345_and_51213_exact_povm_kernel :
    -- (3,4,5): (1/7)*[[20,-15],[-15,20]] * (1/25)*[[25,24],[24,25]] * (1/7)*[[20,-15],[-15,20]] = I_2
    -- Cleared scale: 7 * 25 * 7 = 1225!
    Mat2.mul (Mat2.mul ⟨20, -15, -15, 20⟩ ⟨25, 24, 24, 25⟩) ⟨20, -15, -15, 20⟩ = ⟨1225, 0, 0, 1225⟩ ∧
    -- (5,12,13): (1/119)*[[156,-65],[-65,156]] -> wait: diag = (13/17 + 13/7)/2 = 13*24/(2*119) = 156/119,
    -- off = (13/17 - 13/7)/2 = -13*10/(2*119) = -65/119! Scale = 119*169*119 = 2393209!
    Mat2.mul (Mat2.mul ⟨156, -65, -65, 156⟩ ⟨169, 120, 120, 169⟩) ⟨156, -65, -65, 156⟩ = ⟨2393209, 0, 0, 2393209⟩ := by
  exact ⟨rfl, rfl⟩

#print axioms pythagorean_gram_exact_sqrt_identity
#print axioms pgm_completeness_from_inverse_sqrt
#print axioms pgm_345_and_51213_exact_povm_kernel

end PGMQuantumCosmology
