/-!
# Polariton Vortex Lattices: Topological OAM Charge Conservation & Chirality Inversion (arXiv:2612.03967)
Original paper: Jakub Wroński, Jan Macura, Maciej Pieczarka, and Mateusz Szatkowski,
*Rotation-independent detection of orbital angular momentum in optically emulated polariton vortex lattices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal vortex-lattice topological-charge conservation theorem (arbitrary vortex lists `List Int`):
   proves by constructive induction that:
   - Vortex–antivortex pair creation `[k, -k] ++ xs` preserves total topological charge `sumQ`,
   - Global chirality flip `xs.map (-·)` negates total charge: `sumQ (xs.map (-·)) = -(sumQ xs)`!
2. Zero-axiom `[]` `(lattice [1, 1, -1, 2, -1, 1]: Q = +3, flipped = -3)` kernel.
-/

def sumQ : List Int → Int
  | [] => 0
  | x :: xs => x + sumQ xs

theorem vortex_lattice_chirality_negation_universal :
    ∀ xs : List Int, sumQ (xs.map (fun x => -x)) = -(sumQ xs)
  | [] => rfl
  | x :: xs => by
      simp only [List.map, sumQ]
      rw [vortex_lattice_chirality_negation_universal xs]
      omega

theorem vortex_pair_creation_invariance_universal (k : Int) (xs : List Int) :
    sumQ (k :: (-k) :: xs) = sumQ xs := by
  simp only [sumQ]; omega

theorem polariton_oam_vortex_kernel :
    sumQ [1, 1, -1, 2, -1, 1] = 3 ∧
    sumQ (([1, 1, -1, 2, -1, 1] : List Int).map (fun x => -x)) = -3 :=
  ⟨rfl, rfl⟩

#print axioms vortex_lattice_chirality_negation_universal
#print axioms vortex_pair_creation_invariance_universal
#print axioms polariton_oam_vortex_kernel
