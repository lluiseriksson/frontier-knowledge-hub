/-!
# Strong-Lensing Mass-Sheet Transformation (MST) Image-Position Degeneracy (arXiv:2612.02902)
Original paper: Marco Lombardi,
*Hidden priors in strong-lensing likelihoods - The source position, the mass sheet, and a contrast likelihood*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Falco–Gorenstein–Shapiro Mass-Sheet Transformation (MST) invariance theorem:
   for cleared mass-sheet factor `lam / D`, image angle `th`, deflection `al`, and source `beta = th - al`,
   proves that the MST-transformed deflection `al_lam = lam * al + (D - lam) * th` (over `D`) maps
   EVERY multiple image `th` to the EXACT rescaled source `D * th - al_lam = lam * beta`!
2. Zero-axiom `[]` `(D=5, lam=4, th=10, beta=2 -> transformed source = 8/5 = (4/5)*2)` kernel.
-/

theorem strong_lensing_mst_image_invariance_universal (D lam th al : Int) :
    D * th - (lam * al + (D - lam) * th) = lam * (th - al) := by
  rw [Int.sub_mul D lam th, Int.mul_sub lam th al]
  omega

theorem strong_lens_mst_kernel :
    ((5 * 10 - (4 * 8 + (5 - 4) * 10) : Int) = 4 * (10 - 8)) ∧ ((4 * (10 - 8) : Int) = 8) :=
  ⟨rfl, rfl⟩

#print axioms strong_lensing_mst_image_invariance_universal
#print axioms strong_lens_mst_kernel
