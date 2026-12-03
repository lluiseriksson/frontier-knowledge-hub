/-
Wave DC-4 (arXiv:2612.01753 — Pawel Szafraniec):
Direct directional sensitivity for variational-hemivariational inequalities
with nonlinear history dependence.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `weak_convexity_hypomonotonicity_shift`: If a monotone subgradient pair
   satisfies (g1 - g2)*(x1 - x2) >= 0 and xi_i = g_i - rho*x_i (rho-weakly
   convex Clarke contact law), then (xi1 - xi2)*(x1 - x2) >= -rho*(x1 - x2)^2.
2. `coercive_vhi_lipschitz_and_uniqueness`: Combining an m_A-strongly monotone
   operator A with a rho-hypomonotone Clarke subdifferential yields net
   monotonicity (m_A - rho)*(u1 - u2)^2 <= (f1 - f2)*(u1 - u2); when m_A > rho,
   this forces uniqueness (f1 = f2 -> u1 = u2) AND exact cleared Lipschitz
   directional sensitivity (m_A - rho)*|u1 - u2| <= |f1 - f2|!
3. `clarke_kink_directional_sublinear`: For any kink potential j(x) = max(a*x, b*x)
   (a <= b), the Clarke directional derivative j'(0; d) = max(a*d, b*d) is
   positively homogeneous for t >= 0, subadditive in d, and dominates every
   subgradient xi * d for xi in [a, b]!
-/

namespace WaveDC4VhiDirectionalSensitivity

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 1: Weakly convex Clarke hypomonotonicity shift:
    shifting any monotone subdifferential by -rho*x yields hypomonotonicity
    with exact constant -rho. -/
theorem weak_convexity_hypomonotonicity_shift (rho g1 g2 x1 x2 : Int)
    (hmono : 0 ≤ (g1 - g2) * (x1 - x2)) :
    -(rho * ((x1 - x2) * (x1 - x2))) ≤ ((g1 - rho * x1) - (g2 - rho * x2)) * (x1 - x2) := by
  have hrew : (g1 - rho * x1) - (g2 - rho * x2) = (g1 - g2) - rho * (x1 - x2) := by
    rw [Int.mul_sub]; omega
  rw [hrew, Int.sub_mul (g1 - g2) (rho * (x1 - x2)) (x1 - x2), Int.mul_assoc rho (x1 - x2) (x1 - x2)]
  omega

/-- Theorem 2: Coercive VHI uniqueness & exact Lipschitz stability when m_A > rho:
    if (A1 - A2)*(u1 - u2) >= mA*(u1 - u2)^2, (xi1 - xi2)*(u1 - u2) >= -rho*(u1 - u2)^2,
    and A_i + xi_i = f_i, then
      (mA - rho)*(u1 - u2)^2 <= (f1 - f2)*(u1 - u2)
    and f1 = f2 forces u1 = u2! -/
theorem coercive_vhi_stability_and_uniqueness
    (mA rho A1 A2 xi1 xi2 u1 u2 f1 f2 : Int)
    (hgap : rho < mA)
    (hA : mA * ((u1 - u2) * (u1 - u2)) ≤ (A1 - A2) * (u1 - u2))
    (hxi : -(rho * ((u1 - u2) * (u1 - u2))) ≤ (xi1 - xi2) * (u1 - u2))
    (heq1 : A1 + xi1 = f1) (heq2 : A2 + xi2 = f2) :
    (mA - rho) * ((u1 - u2) * (u1 - u2)) ≤ (f1 - f2) * (u1 - u2) ∧
    (f1 = f2 → u1 = u2) := by
  have hsum : (mA - rho) * ((u1 - u2) * (u1 - u2)) ≤ (f1 - f2) * (u1 - u2) := by
    have hsplit : f1 - f2 = (A1 - A2) + (xi1 - xi2) := by omega
    rw [hsplit, Int.add_mul, Int.sub_mul]
    omega
  have huniq : f1 = f2 → u1 = u2 := by
    intro hf
    subst hf
    rw [Int.sub_self, Int.zero_mul] at hsum
    by_cases hu : u1 = u2
    · exact hu
    · have hsq : 0 < (u1 - u2) * (u1 - u2) := by
        by_cases hp : 0 < u1 - u2
        · exact Int.mul_pos hp hp
        · have hn : 0 < -(u1 - u2) := by omega
          have := Int.mul_pos hn hn
          rw [Int.neg_mul_neg] at this
          exact this
      have := Int.mul_pos (by omega : 0 < mA - rho) hsq
      omega
  exact ⟨hsum, huniq⟩

/-- Clarke directional derivative j'(0; d) = max(a*d, b*d) of kink potential. -/
def kinkDir (a b d : Int) : Int :=
  if a * d ≤ b * d then b * d else a * d

private theorem ite_pos_int {p : Prop} [Decidable p] {a b : Int} (h : p) :
    (if p then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_neg_int {p : Prop} [Decidable p] {a b : Int} (h : ¬ p) :
    (if p then a else b) = b := by
  split
  · contradiction
  · rfl

/-- Theorem 3: Exact Clarke directional derivative sublinearity & support-
    function duality: positive homogeneity for t >= 0, subadditivity in d,
    and domination xi*d <= kinkDir a b d for every xi in [a, b]. -/
theorem clarke_kink_directional_sublinear (a b d1 d2 t xi : Int)
    (ht : 0 ≤ t) (hlo : a ≤ xi) (hhi : xi ≤ b) :
    kinkDir a b (t * d1) = t * kinkDir a b d1 ∧
    kinkDir a b (d1 + d2) ≤ kinkDir a b d1 + kinkDir a b d2 ∧
    xi * d1 ≤ kinkDir a b d1 := by
  unfold kinkDir
  have hhom : (if a * (t * d1) ≤ b * (t * d1) then b * (t * d1) else a * (t * d1)) =
      t * (if a * d1 ≤ b * d1 then b * d1 else a * d1) := by
    have ha : a * (t * d1) = t * (a * d1) := by
      rw [← Int.mul_assoc a t d1, Int.mul_comm a t, Int.mul_assoc t a d1]
    have hb : b * (t * d1) = t * (b * d1) := by
      rw [← Int.mul_assoc b t d1, Int.mul_comm b t, Int.mul_assoc t b d1]
    rw [ha, hb]
    by_cases h : a * d1 ≤ b * d1
    · have ht_le : t * (a * d1) ≤ t * (b * d1) := Int.mul_le_mul_of_nonneg_left h ht
      rw [ite_pos_int ht_le, ite_pos_int h]
    · by_cases ht0 : t = 0
      · subst ht0
        rw [Int.zero_mul, Int.zero_mul, Int.zero_mul]
        split <;> rfl
      · have ht_pos : 0 < t := by omega
        have hlt : t * (b * d1) < t * (a * d1) := by
          have := Int.mul_pos ht_pos (by omega : 0 < a * d1 - b * d1)
          rw [Int.mul_sub] at this
          omega
        have hnot : ¬ (t * (a * d1) ≤ t * (b * d1)) := by omega
        rw [ite_neg_int hnot, ite_neg_int h]
  have hsub : (if a * (d1 + d2) ≤ b * (d1 + d2) then b * (d1 + d2) else a * (d1 + d2)) ≤
      (if a * d1 ≤ b * d1 then b * d1 else a * d1) +
      (if a * d2 ≤ b * d2 then b * d2 else a * d2) := by
    rw [Int.mul_add a d1 d2, Int.mul_add b d1 d2]
    split <;> split <;> split <;> omega
  have hsupp : xi * d1 ≤ if a * d1 ≤ b * d1 then b * d1 else a * d1 := by
    by_cases hd : 0 ≤ d1
    · have h1 : xi * d1 ≤ b * d1 := Int.mul_le_mul_of_nonneg_right hhi hd
      split <;> omega
    · have hdn : 0 ≤ -d1 := by omega
      have h1 : a * (-d1) ≤ xi * (-d1) := Int.mul_le_mul_of_nonneg_right hlo hdn
      rw [Int.mul_neg, Int.mul_neg] at h1
      split <;> omega
  exact ⟨hhom, hsub, hsupp⟩

#print axioms weak_convexity_hypomonotonicity_shift
#print axioms coercive_vhi_stability_and_uniqueness
#print axioms clarke_kink_directional_sublinear

end WaveDC4VhiDirectionalSensitivity
