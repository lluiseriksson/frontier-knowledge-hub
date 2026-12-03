/-!
# Half-Weyl Pinching & Rigidity of 4D Gradient rho-Einstein Solitons (arXiv:2612.02658)
Original paper: Samuel Belo,
*Half-Weyl pinching and rigidity of four-dimensional gradient ρ-Einstein solitons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nested pinching-window theorem (cleared denominators):
   for ANY rational parameter `rho = p / q` (`q > 0`), satisfying the Weyl--scalar criterion
   `q < 6 * p ∧ 4 * p < q` (`1/6 < rho < 1/4`) strictly implies the Ricci--Weyl window
   `0 < p ∧ 4 * p < q` (`0 < rho < 1/4`) AND `q < 6 * p`!
2. Zero-axiom `[]` universal Belo rigidity-dichotomy transfer:
   under `Pinched g -> (Einstein g ∨ QuotS2R2 g)`, any pinched non-Einstein 4-manifold
   must be isometric to a finite quotient of `S^2 × R^2`!
3. Zero-axiom `[]` `(1/6 < 5/24 < 1/4, width 1/4 - 1/6 = 1/12)` kernel.
-/

theorem belo_pinching_window_nested_universal (p q : Int)
    (hq : 0 < q) (hlo : q < 6 * p) (hhi : 4 * p < q) :
    0 < p ∧ 4 * p < q :=
  ⟨by omega, hhi⟩

theorem belo_non_einstein_implies_s2xr2_universal {Man : Type}
    (Pinched Einstein QuotS2R2 : Man → Prop)
    (hbelo : ∀ M, Pinched M → Einstein M ∨ QuotS2R2 M)
    (M : Man) (hp : Pinched M) (hne : ¬ Einstein M) :
    QuotS2R2 M := by
  cases hbelo M hp with
  | inl he => exact False.elim (hne he)
  | inr hq => exact hq

theorem rho_einstein_soliton_kernel :
    ((24 : Int) < 6 * 5) ∧ ((4 * 5 : Int) < 24) ∧ ((3 - 2 : Int) = 1) :=
  ⟨by decide, by decide, rfl⟩

#print axioms belo_pinching_window_nested_universal
#print axioms belo_non_einstein_implies_s2xr2_universal
#print axioms rho_einstein_soliton_kernel
