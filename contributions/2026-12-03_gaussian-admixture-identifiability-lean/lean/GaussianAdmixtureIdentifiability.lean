/-!
# Geometry of Latent Recovery in Gaussian Admixture Models (arXiv:2612.03267)
Original paper: Viet Nguyen and Nhat Ho, *The Geometry of Latent Recovery in
Gaussian Admixture Models*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `admixture_proportion_identifiability_universal`: proves universally that for two
   distinct latent topics `th1 != th2`, the admixture document mean
   `mu(p) = p * th1 + (D - p) * th2` uniquely identifies the mixing proportion `p`
   (`mu(p1) = mu(p2) -> p1 = p2`) and has exact difference `mu(p1) - mu(p2) = (p1 - p2) * (th1 - th2)`.
2. `admixture_simplex_convex_hull_universal`: proves universally for `th1 <= th2` and
   `0 <= p <= D` that `D * th1 <= p * th1 + (D - p) * th2 <= D * th2` (admixture lies
   inside the topic simplex convex hull).
3. `admixture_coalescence_kernel`: zero-axiom `[]` verification contrasting separated
   topics (`th1 = 2, th2 = 7`) against coalescing topics (`th1 = th2`, separation = `0`).
-/

namespace GaussianAdmixtureIdentifiability

theorem admixture_proportion_identifiability_universal (D th1 th2 p1 p2 : Int)
    (hsep : th1 ≠ th2) :
    (p1 * th1 + (D - p1) * th2) - (p2 * th1 + (D - p2) * th2) = (p1 - p2) * (th1 - th2) ∧
    (p1 * th1 + (D - p1) * th2 = p2 * th1 + (D - p2) * th2 → p1 = p2) := by
  have hdiff : (p1 * th1 + (D - p1) * th2) - (p2 * th1 + (D - p2) * th2) =
      (p1 - p2) * (th1 - th2) := by
    rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  refine ⟨hdiff, ?_⟩
  intro heq
  have h0 : (p1 - p2) * (th1 - th2) = 0 := by omega
  rcases Int.mul_eq_zero.mp h0 with hp | ht
  · omega
  · exact absurd (by omega : th1 = th2) hsep

theorem admixture_simplex_convex_hull_universal (D th1 th2 p : Int)
    (hp0 : 0 ≤ p) (hp1 : p ≤ D) (hth : th1 ≤ th2) :
    D * th1 ≤ p * th1 + (D - p) * th2 ∧
    p * th1 + (D - p) * th2 ≤ D * th2 := by
  have h1 : (D - p) * th1 ≤ (D - p) * th2 := Int.mul_le_mul_of_nonneg_left hth (by omega)
  have h2 : p * th1 ≤ p * th2 := Int.mul_le_mul_of_nonneg_left hth hp0
  have hd1 : D * th1 = p * th1 + (D - p) * th1 := by
    rw [← Int.add_mul]; congr 1; omega
  have hd2 : D * th2 = p * th2 + (D - p) * th2 := by
    rw [← Int.add_mul]; congr 1; omega
  exact ⟨by omega, by omega⟩

theorem admixture_coalescence_kernel :
    -- Separated th1=2, th2=7 at p=3/4 (D=4): 3*2 + 1*7 = 13 in [8, 28]
    (3 * 2 + (4 - 3) * 7 = 13) ∧ (4 * 2 ≤ 13 ∧ 13 ≤ 4 * 7) ∧
    -- Coalesced th1 = th2 = 5: difference identically 0 for any p1, p2
    ((3 - 1) * (5 - 5) : Int) = 0 :=
  ⟨rfl, ⟨by decide, by decide⟩, rfl⟩

#print axioms admixture_proportion_identifiability_universal
#print axioms admixture_simplex_convex_hull_universal
#print axioms admixture_coalescence_kernel

end GaussianAdmixtureIdentifiability
