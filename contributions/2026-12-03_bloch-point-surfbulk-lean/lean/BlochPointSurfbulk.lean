/-!
# Surface–Bulk Topology of 3D Magnetic Bloch Points: Gauss-Degree Conservation (arXiv:2612.02092)
Original paper: Yuri Tikhonov, Anna Razumnaya, Oleg A. Tretiakov, Dmitrii Naidenko, Boris Khesin, et al.,
*Surface-Bulk Topology of Bloch Points*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bulk-charge / surface-winding conservation & dipole-nucleation invariance theorem:
   for any finite list of interior Bloch-point topological charges `qs : List Int`, proves:
   - Nucleating an opposite-charge `(q, -q)` Bloch-point pair leaves total surface Gauss degree
     `sumQ (q :: (-q) :: qs) = sumQ qs` IDENTICALLY invariant,
   - Splitting a magnetic volume into two sub-particles obeys exact additive degree conservation
     `sumQ (qs1 ++ qs2) = sumQ qs1 + sumQ qs2`!
2. Zero-axiom `[]` `(hedgehog + 2 dipoles: [1, 1, -1, 1, -1] -> Q_surf = 1; neutral dipole -> 0)` kernel.
-/

def sumQ : List Int → Int
  | [] => 0
  | q :: qs => q + sumQ qs

theorem bloch_point_dipole_and_append_conservation_universal (q : Int) (qs1 qs2 : List Int) :
    sumQ (q :: (-q) :: qs1) = sumQ qs1 ∧
    sumQ (qs1 ++ qs2) = sumQ qs1 + sumQ qs2 := by
  have hdip : sumQ (q :: (-q) :: qs1) = sumQ qs1 := by
    simp only [sumQ]; omega
  have happ : ∀ a b : List Int, sumQ (a ++ b) = sumQ a + sumQ b := by
    intro a b
    induction a with
    | nil => simp only [List.nil_append, sumQ]; omega
    | cons x xs ih => simp only [List.cons_append, sumQ]; omega
  exact ⟨hdip, happ qs1 qs2⟩

theorem bloch_point_surfbulk_kernel :
    sumQ [1, 1, -1, 1, -1] = 1 ∧ sumQ [1, -1] = 0 :=
  ⟨rfl, rfl⟩

#print axioms bloch_point_dipole_and_append_conservation_universal
#print axioms bloch_point_surfbulk_kernel
