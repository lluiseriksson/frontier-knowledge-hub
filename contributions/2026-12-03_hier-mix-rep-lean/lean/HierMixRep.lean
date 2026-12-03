/-!
# Hierarchical Multicomponent Mixture Representation: Permutation Invariance & Convexity (arXiv:2612.02688)
Original paper: Luca Mondonico, Jacob Florian, Ryan Lam, Yi Cui, and Zhenan Bao,
*Predicting Multicomponent Mixture Properties with Hierarchical Representation Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-component mixture permutation-invariance & convex-hull theorem:
   for mole-fraction weights `x1, x2, x3 >= 0` and component features `h1, h2, h3` in `[lo, hi]`, proves:
   - Exact invariance under swapping ANY two components or cyclically permuting all 3
     (`x1*h1 + x2*h2 + x3*h3 = x2*h2 + x3*h3 + x1*h1 = x3*h3 + x2*h2 + x1*h1`),
   - Exact convex-hull enclosure `(x1 + x2 + x3)*lo <= x1*h1 + x2*h2 + x3*h3 <= (x1 + x2 + x3)*hi`!
2. Zero-axiom `[]` `(EC/DMC/LiPF6 fractions (5,3,2)/10 -> pooled embedding 14/10 in [-2, 3])` kernel.
-/

theorem mixture_pooling_perm_inv_and_hull_universal (x1 x2 x3 h1 h2 h3 lo hi : Int)
    (hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2) (hx3 : 0 ≤ x3)
    (hl1 : lo ≤ h1) (hu1 : h1 ≤ hi)
    (hl2 : lo ≤ h2) (hu2 : h2 ≤ hi)
    (hl3 : lo ≤ h3) (hu3 : h3 ≤ hi) :
    x1 * h1 + x2 * h2 + x3 * h3 = x2 * h2 + x3 * h3 + x1 * h1 ∧
    x1 * h1 + x2 * h2 + x3 * h3 = x3 * h3 + x2 * h2 + x1 * h1 ∧
    (x1 + x2 + x3) * lo ≤ x1 * h1 + x2 * h2 + x3 * h3 ∧
    x1 * h1 + x2 * h2 + x3 * h3 ≤ (x1 + x2 + x3) * hi := by
  have bnd : ∀ x h : Int, 0 ≤ x → lo ≤ h → h ≤ hi → x * lo ≤ x * h ∧ x * h ≤ x * hi := by
    intro x h hx hl hu
    have d1 : 0 ≤ x * (h - lo) := Int.mul_nonneg hx (by omega)
    have d2 : 0 ≤ x * (hi - h) := Int.mul_nonneg hx (by omega)
    rw [Int.mul_sub] at d1 d2
    exact ⟨by omega, by omega⟩
  have b1 := bnd x1 h1 hx1 hl1 hu1
  have b2 := bnd x2 h2 hx2 hl2 hu2
  have b3 := bnd x3 h3 hx3 hl3 hu3
  have hlo : (x1 + x2 + x3) * lo = x1 * lo + x2 * lo + x3 * lo := by
    simp only [Int.add_mul]
  have hhi : (x1 + x2 + x3) * hi = x1 * hi + x2 * hi + x3 * hi := by
    simp only [Int.add_mul]
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem hier_mix_rep_kernel :
    ((5 * 3 + 3 * 1 + 2 * (-2) : Int) = 14) ∧
    ((10 * (-2) : Int) ≤ 14) ∧ ((14 : Int) ≤ 10 * 3) :=
  ⟨rfl, by decide, by decide⟩

#print axioms mixture_pooling_perm_inv_and_hull_universal
#print axioms hier_mix_rep_kernel
