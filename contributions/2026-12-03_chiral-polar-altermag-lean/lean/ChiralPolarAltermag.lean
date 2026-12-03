/-!
# Chiral Polar `d`-Wave Altermagnets: Exact Even/Odd Magnetochiral Decomposition (arXiv:2612.01564)
Original paper: Palanichamy Gayathri, Biplab Sanyal, and Jonas Fransson,
*Chiral polar `d`-wave altermagnets with magnetochiral spin splitting in two-dimensional hybrid metal halides*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal chiral-polar `d`-wave altermagnet decomposition theorem (`Δ(k) = lam*kx + tJ*(kx² - ky²)`):
   for EVERY `(lam, tJ, kx, ky : Int)`, proves:
   - Exact symmetric part extracts pure `d`-wave altermagnetism: `Δ(k) + Δ(-k) = 2 * (tJ * (kx² - ky²))`,
   - Exact antisymmetric part extracts pure magnetochiral splitting: `Δ(k) - Δ(-k) = 2 * (lam * kx)`,
   - Nonzero polar chirality (`lam * kx ≠ 0`) STRICTLY breaks inversion (`Δ(-k) ≠ Δ(k)`)!
2. Zero-axiom `[]` `(lam = 2, tJ = 3, k = (1, 2) -> Δ(k) = -7, Δ(-k) = -11, sum = -18, diff = +4)` kernel.
-/

def chiralAlt (lam tJ kx ky : Int) : Int := lam * kx + tJ * (kx * kx - ky * ky)

theorem chiral_polar_altermagnet_decomposition_universal (lam tJ kx ky : Int) :
    chiralAlt lam tJ kx ky + chiralAlt lam tJ (-kx) (-ky) = 2 * (tJ * (kx * kx - ky * ky)) ∧
    chiralAlt lam tJ kx ky - chiralAlt lam tJ (-kx) (-ky) = 2 * (lam * kx) ∧
    (lam * kx ≠ 0 → chiralAlt lam tJ (-kx) (-ky) ≠ chiralAlt lam tJ kx ky) := by
  have hkx : (-kx) * (-kx) = kx * kx := Int.neg_mul_neg kx kx
  have hky : (-ky) * (-ky) = ky * ky := Int.neg_mul_neg ky ky
  simp only [chiralAlt, hkx, hky, Int.mul_neg]
  exact ⟨by omega, by omega, fun h heq => by omega⟩

theorem chiral_polar_altermag_kernel :
    chiralAlt 2 3 1 2 = -7 ∧ chiralAlt 2 3 (-1) (-2) = -11 :=
  ⟨rfl, rfl⟩

#print axioms chiral_polar_altermagnet_decomposition_universal
#print axioms chiral_polar_altermag_kernel
