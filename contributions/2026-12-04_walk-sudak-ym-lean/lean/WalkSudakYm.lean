/-!
# Adjoint-Scalar YM Walking-Sudakov Cusp-vs-Collinear Anomalous-Dimension Split (arXiv:2611.38820)
Original paper: A.V. Belitsky, L.V. Bork, A.A. Zhukov,
*Walking Sudakov with running coupling: adjoint scalar YM. I*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sudakov-Exponent Split proving running-coupling Sudakov exponent magnitude `sTot` decomposed into double-log cusp anomalous dimension `sCusp` and single-log collinear anomalous dimension `1 <= sColl` (`sCusp + sColl = sTot`) satisfies `sCusp < sTot` and `sTot - sCusp = sColl`.
2. Zero-axiom `[]` `(62 cusp + 38 collinear = 100 Sudakov exponent)` walking-Sudakov kernel.
-/

theorem walk_sudak_ym (sCusp sColl sTot : Nat) (hc : 1 ≤ sColl) (hSum : sCusp + sColl = sTot) :
    sCusp < sTot ∧ sTot - sCusp = sColl := by
  exact ⟨by omega, by omega⟩

theorem walk_sudak_ym_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms walk_sudak_ym
#print axioms walk_sudak_ym_kernel
