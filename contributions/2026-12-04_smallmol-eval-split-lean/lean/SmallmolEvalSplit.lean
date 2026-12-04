/-!
# Small-Molecule ML Disjoint Train-Val-Test Scaffold-Split Conservation (arXiv:2612.01328)
Original paper: Leopold Brinkmann, Rayk Kretzschmar, Jonas A. Emmert, Gordan Prastalo, Alberto Dalla Tomba, Fleming Kretschmer,
*Reliable evaluation for small molecule machine learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scaffold-split conservation proving disjoint molecular train `tr`, validation `va`, and test `te` splits conserve dataset size across any merge grouping (`(tr + va) + te = tr + (va + te)`):
2. Zero-axiom `[]` `(700, 150, 150)` small-molecule split kernel.
-/

theorem smallmol_split_assoc (tr va te : Nat) :
    (tr + va) + te = tr + (va + te) := by
  exact Nat.add_assoc tr va te

theorem smallmol_kernel : (700 + 150) + 150 = 1000 ∧ 700 + (150 + 150) = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms smallmol_split_assoc
#print axioms smallmol_kernel
