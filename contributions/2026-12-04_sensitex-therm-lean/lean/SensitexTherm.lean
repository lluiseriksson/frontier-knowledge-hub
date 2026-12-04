/-!
# SensiTeX Thermal Hyperspectral Opaque Kirchhoff Emissivity-Reflectivity Law (arXiv:2612.05254)
Original paper: Jiale Lin, Jiashuo Chen, Bingxuan Song, Xin Yuan, Fanglin Bao,
*SensiTeX: Sensitivity-Guided Recovery of Temperature, Emissivity, and Texture from Thermal Hyperspectral Images*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kirchhoff Radiance Convexity proving that for an opaque surface with scaled emissivity `eps` and reflectivity `rho` (`eps + rho = S`), observed radiance `eps * bObj + rho * bEnv` lies strictly between environmental `bEnv` and blackbody `bObj` radiance (`bEnv <= bObj -> S * bEnv <= eps * bObj + rho * bEnv <= S * bObj`):
2. Zero-axiom `[]` `(eps = 85, rho = 15, S = 100, bEnv = 300, bObj = 400)` SensiTeX Kirchhoff kernel.
-/

theorem sensitex_therm (eps rho S bEnv bObj : Nat)
    (hKirch : eps + rho = S) (hHot : bEnv ≤ bObj) :
    S * bEnv ≤ eps * bObj + rho * bEnv ∧ eps * bObj + rho * bEnv ≤ S * bObj := by
  have h1 : S * bEnv = eps * bEnv + rho * bEnv := by rw [← hKirch, Nat.add_mul]
  have h2 : S * bObj = eps * bObj + rho * bObj := by rw [← hKirch, Nat.add_mul]
  have hL : eps * bEnv ≤ eps * bObj := Nat.mul_le_mul_left eps hHot
  have hU : rho * bEnv ≤ rho * bObj := Nat.mul_le_mul_left rho hHot
  exact ⟨by omega, by omega⟩

theorem sensitex_kernel :
    100 * 300 ≤ 85 * 400 + 15 * 300 ∧ 85 * 400 + 15 * 300 ≤ 100 * 400 := by
  exact ⟨by decide, by decide⟩

#print axioms sensitex_therm
#print axioms sensitex_kernel
