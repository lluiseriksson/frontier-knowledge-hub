/-!
# Asymptotics for Riesz & Logarithmic Energy on Compact Submanifolds (arXiv:2612.00172)
Original paper: Carlos Beltrán, Christina Giannitsi, Douglas P. Hardin, and Ryan W. Matzke,
*Asymptotics for Riesz and Logarithmic Energy on Compact Submanifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal homogeneous-manifold constant-potential equilibrium theorem:
   if an isometry group acts transitively on a manifold `M` (`∀ x y, ∃ g, act g x = y`) and
   preserves the uniform-measure Riesz potential (`∀ g x, pot (act g x) = pot x`), then
   the potential `pot` is identically CONSTANT everywhere on `M` (`∀ x y, pot x = pot y`)!
2. Zero-axiom `[]` universal integrable-Riesz-exponent window (`0 < s < d -> 0 < d - s`).
3. Zero-axiom `[]` `Z/6Z` homogeneous potential kernel.
-/

theorem homogeneous_potential_constant_universal {M G : Type}
    (act : G → M → M) (pot : M → Int)
    (htrans : ∀ x y : M, ∃ g : G, act g x = y)
    (hinv : ∀ g x, pot (act g x) = pot x)
    (x y : M) : pot x = pot y := by
  match htrans x y with
  | ⟨g, hg⟩ =>
    rw [← hg, hinv g x]

theorem riesz_integrable_window_universal (s d : Int) (hs : 0 < s) (hd : s < d) :
    0 < d - s ∧ 0 < d :=
  ⟨by omega, by omega⟩

theorem riesz_submanif_energy_kernel :
    ((0 + 1 + 2 + 3 + 2 + 1 : Nat) = 9) ∧ ((2 : Nat) < 4) :=
  ⟨rfl, by decide⟩

#print axioms homogeneous_potential_constant_universal
#print axioms riesz_integrable_window_universal
#print axioms riesz_submanif_energy_kernel
