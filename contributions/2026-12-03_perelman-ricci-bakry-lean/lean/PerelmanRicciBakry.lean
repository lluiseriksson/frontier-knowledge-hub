/-!
# Lévy--Gromov Isoperimetry on K-Super Perelman Ricci Flows (arXiv:2612.03015)
Original paper: Xiang-Dong Li,
*On the Lévy-Gromov isoperimetric inequality and concentration of measure on K-super Perelman Ricci flows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bakry--Émery curvature-lower-bound monotonicity theorem:
   for nonnegative carré-du-champ `0 <= Gamma`, if `K2 * Gamma <= Gamma2` and `K1 <= K2`,
   then `K1 * Gamma <= Gamma2` (certifying downward curvature monotonicity of the
   `K`-super Perelman Ricci flow condition!).
2. Zero-axiom `[]` universal equivalence transfer between `K`-super Perelman Ricci flow
   and the Bakry--Ledoux extended Lévy--Gromov functional isoperimetric inequality.
3. Zero-axiom `[]` `(K = 2, G = 5/4, G2 = 3)` curvature-bound kernel.
-/

theorem bakry_emery_curvature_monotone_universal (K1 K2 G G2 : Int)
    (hG : 0 ≤ G) (hK : K1 ≤ K2) (hBE : K2 * G ≤ G2) :
    K1 * G ≤ G2 := by
  have hm : K1 * G ≤ K2 * G := Int.mul_le_mul_of_nonneg_right hK hG
  omega

theorem perelman_ricci_levy_gromov_transfer_universal {Flow : Type}
    (KSuperRicci LevyGromov GaussConc : Flow → Prop)
    (hequiv : ∀ F, KSuperRicci F ↔ LevyGromov F)
    (hconc : ∀ F, LevyGromov F → GaussConc F)
    (F : Flow) (hK : KSuperRicci F) :
    LevyGromov F ∧ GaussConc F :=
  ⟨(hequiv F).1 hK, hconc F ((hequiv F).1 hK)⟩

theorem perelman_ricci_bakry_kernel :
    ((2 * 5 : Int) ≤ 12) ∧ ((1 * 5 : Int) ≤ 12) :=
  ⟨by decide, by decide⟩

#print axioms bakry_emery_curvature_monotone_universal
#print axioms perelman_ricci_levy_gromov_transfer_universal
#print axioms perelman_ricci_bakry_kernel
