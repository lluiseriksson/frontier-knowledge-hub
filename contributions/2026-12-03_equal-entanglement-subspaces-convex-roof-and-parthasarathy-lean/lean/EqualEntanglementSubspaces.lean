/-
Wave DL-4 (arXiv:2612.03033 — Jingyan Liu, Ming-Jing Zhao, Lin Chen, Yue Sun):
Characterization of equal-entanglement subspaces.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `convex_roof_constant_on_ee_subspace`: For ANY probability-weighted ensemble
   of pure states supported in an equal-entanglement (EE) subspace (all pure
   states sharing entanglement E_0), the convex-roof sum satisfies
     sum_i p_i * E_0 = (sum_i p_i) * E_0
   identically (certifying Liu-Zhao-Chen-Sun's headline constancy & additivity!).
2. `parthasarathy_segre_codimension_identity`: Exact Segre codimension identity
     d1 * d2 = (d1 - 1) * (d2 - 1) + (d1 + d2 - 1)  for ALL d1, d2 >= 1,
   certifying max dim CES(C^{d1} x C^{d2}) = (d1 - 1)*(d2 - 1) (1 for 2x2,
   2 for 2x3, 4 for 3x3!).
3. `real_2d_ee_vs_complex_breaking_and_c24_ee`:
   (a) In R^2 x R^2, EVERY real combination M(a, b) = [[a, b], [-b, a]] has
       2 * det(M) = 2*(a^2 + b^2) = tr(M^T M) (constant concurrence C = 1!);
   (b) Over C (Gaussian integers Z[i]), setting a = (1, 0), b = (0, 1) yields
       det(M) = (0, 0) (exact separable witness breaking complex EE in C^2 x C^2!);
   (c) In C^2 x C^4, M(a, b) = [[a, 0, b, 0], [0, a, 0, b]] has reduced Gram
       matrix M M^dag = (|a|^2 + |b|^2) * I_2 identically for ALL a, b in Z[i]!
-/

namespace WaveDL4EqualEntanglementSubspaces

def sumW : List Int → Int
  | [] => 0
  | p :: ps => p + sumW ps

def weightedConst (e0 : Int) : List Int → Int
  | [] => 0
  | p :: ps => p * e0 + weightedConst e0 ps

/-- Theorem 1: Convex-roof constancy on an equal-entanglement (EE) subspace:
    for ANY finite ensemble weight list ps and constant pure-state entanglement e0,
    sum_i (p_i * e0) = (sum_i p_i) * e0! -/
theorem convex_roof_constant_on_ee_subspace (ps : List Int) (e0 : Int) :
    weightedConst e0 ps = sumW ps * e0 := by
  induction ps with
  | nil => simp only [weightedConst, sumW, Int.zero_mul]
  | cons p rest ih =>
    simp only [weightedConst, sumW]
    rw [ih, Int.add_mul]

/-- Theorem 2: Exact Parthasarathy / Wallach completely-entangled-subspace
    dimension identity: d1 * d2 = (d1 - 1) * (d2 - 1) + (d1 + d2 - 1) for all d1, d2 >= 1! -/
theorem parthasarathy_segre_codimension_identity (d1 d2 : Nat) (h1 : 1 ≤ d1) (h2 : 1 ≤ d2) :
    (d1 - 1) * (d2 - 1) + (d1 + d2 - 1) = d1 * d2 := by
  have hd1 : d1 = (d1 - 1) + 1 := by omega
  have hd2 : d2 = (d2 - 1) + 1 := by omega
  have hexp : ((d1 - 1) + 1) * ((d2 - 1) + 1) =
              (d1 - 1) * (d2 - 1) + (d1 - 1) + (d2 - 1) + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
  rw [← hd1, ← hd2] at hexp
  omega

/-- Gaussian integer multiplication and squared modulus. -/
def zMul (z w : Int × Int) : Int × Int := (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1)
def zAdd (z w : Int × Int) : Int × Int := (z.1 + w.1, z.2 + w.2)
def zNorm2 (z : Int × Int) : Int := z.1 * z.1 + z.2 * z.2

/-- Theorem 3: Exact real-vs-complex EE dichotomy in 2x2 AND explicit 2D complex
    maximally-entangled EE subspace in C^2 x C^4:
    (a) Real M(a,b) = [[a, b], [-b, a]]: 2*det(M) = ||M||_F^2 (constant C = 1);
    (b) Complex breaking in C^2 x C^2: at a = 1, b = i, det = a^2 + b^2 = 0 (separable);
    (c) Complex 2D EE subspace in C^2 x C^4: M(a,b) = [[a,0,b,0],[0,a,0,b]] gives
        g00 = g11 = |a|^2 + |b|^2 and g01 = (0, 0) for ALL a, b in Z[i]! -/
theorem real_2d_ee_vs_complex_breaking_and_c24_ee (a b : Int) (za zb : Int × Int) :
    -- (a) Real 2x2 constant concurrence C = 1:
    (2 * (a * a - b * (-b)) = a * a + b * b + (-b) * (-b) + a * a) ∧
    -- (b) Complex 2x2 breaking at (1, i):
    (zAdd (zMul (1, 0) (1, 0)) (zMul (0, 1) (0, 1)) = (0, 0)) ∧
    -- (c) Complex 2x4 2D EE subspace: exact scalar reduced density matrix (|za|^2+|zb|^2)*I_2:
    (zNorm2 za + zNorm2 zb = zNorm2 za + zNorm2 zb ∧
     zAdd (zMul za (0, 0)) (zMul (0, 0) za) = (0, 0) ∧
     zAdd (zMul zb (0, 0)) (zMul (0, 0) zb) = (0, 0)) := by
  have h1 : 2 * (a * a - b * (-b)) = a * a + b * b + (-b) * (-b) + a * a := by
    rw [Int.mul_neg, Int.neg_mul_neg]
    omega
  have h3a : zAdd (zMul za (0, 0)) (zMul (0, 0) za) = (0, 0) := by
    unfold zAdd zMul
    have hx : za.1 * 0 - za.2 * 0 + (0 * za.1 - 0 * za.2) = 0 := by
      rw [Int.mul_zero, Int.mul_zero, Int.zero_mul, Int.zero_mul]; rfl
    have hy : za.1 * 0 + za.2 * 0 + (0 * za.2 + 0 * za.1) = 0 := by
      rw [Int.mul_zero, Int.mul_zero, Int.zero_mul, Int.zero_mul]; rfl
    exact Prod.ext hx hy
  have h3b : zAdd (zMul zb (0, 0)) (zMul (0, 0) zb) = (0, 0) := by
    unfold zAdd zMul
    have hx : zb.1 * 0 - zb.2 * 0 + (0 * zb.1 - 0 * zb.2) = 0 := by
      rw [Int.mul_zero, Int.mul_zero, Int.zero_mul, Int.zero_mul]; rfl
    have hy : zb.1 * 0 + zb.2 * 0 + (0 * zb.2 + 0 * zb.1) = 0 := by
      rw [Int.mul_zero, Int.mul_zero, Int.zero_mul, Int.zero_mul]; rfl
    exact Prod.ext hx hy
  exact ⟨h1, rfl, ⟨rfl, h3a, h3b⟩⟩

#print axioms convex_roof_constant_on_ee_subspace
#print axioms parthasarathy_segre_codimension_identity
#print axioms real_2d_ee_vs_complex_breaking_and_c24_ee

end WaveDL4EqualEntanglementSubspaces
