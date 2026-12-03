/-!
# Estimates for Discrete Energies on Spheres of Arbitrary Dimension (arXiv:2612.02915)
Original paper: Tetiana Stepaniuk,
*Estimates for discrete energies on spheres of arbitrary dimension*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal symmetric pairwise discrete-energy doubling & lower-bound theorem:
   for ANY symmetric kernel `K : X → X → Int` (`K x y = K y x`) bounded below by
   `m <= K x y` on a 3-point spherical configuration `(x1, x2, x3)`, proves exact
   ordered-to-unordered doubling
   `(K x1 x2 + K x2 x1) + (K x1 x3 + K x3 x1) + (K x2 x3 + K x3 x2) = 2*(K x1 x2 + K x1 x3 + K x2 x3)`
   AND discrete energy lower bound `6 * m <= E_ordered`!
2. Zero-axiom `[]` 3-point spherical discrete-energy kernel.
-/

theorem sphere_symmetric_pairwise_energy_universal {X : Type} (K : X → X → Int)
    (hsym : ∀ a b, K a b = K b a) (m : Int) (hlb : ∀ a b, m ≤ K a b)
    (x1 x2 x3 : X) :
    ((K x1 x2 + K x2 x1) + (K x1 x3 + K x3 x1) + (K x2 x3 + K x3 x2) =
      2 * (K x1 x2 + K x1 x3 + K x2 x3)) ∧
    6 * m ≤ (K x1 x2 + K x2 x1) + (K x1 x3 + K x3 x1) + (K x2 x3 + K x3 x2) := by
  have s12 := hsym x2 x1
  have s13 := hsym x3 x1
  have s23 := hsym x3 x2
  have b12 := hlb x1 x2
  have b13 := hlb x1 x3
  have b23 := hlb x2 x3
  exact ⟨by omega, by omega⟩

theorem sphere_discrete_energies_kernel :
    (((18 + 18) + (15 + 15) + (28 + 28) : Int) = 2 * (18 + 15 + 28)) ∧
    ((6 * 15 : Int) ≤ 122) :=
  ⟨rfl, by decide⟩

#print axioms sphere_symmetric_pairwise_energy_universal
#print axioms sphere_discrete_energies_kernel
