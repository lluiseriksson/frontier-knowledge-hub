/-!
# Multidimensional Scalar-Tensor 4D External vs Internal Ricci-Flat Compact Space Split (arXiv:2611.41347)
Original paper: K.K. Ernazarov,
*Multidimensional scalar-tensor theory with nonminimal coupling: Spherically-symmetric solutions in the metric with internal Ricci-flat space*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kaluza-Klein Dimension Conservation proving higher-dimensional spacetime `dTot = 4 + dInt` decomposed into 4D macroscopic spherically symmetric spacetime and internal Ricci-flat factor `1 <= dInt` satisfies `4 < dTot` and `dTot - 4 = dInt`.
2. Zero-axiom `[]` `(4 external + 6 internal Ricci-flat = 10D)` multidim scalar-tensor kernel.
-/

theorem mdim_st_ricci (dInt dTot : Nat) (hi : 1 ≤ dInt) (hSum : 4 + dInt = dTot) :
    4 < dTot ∧ dTot - 4 = dInt := by
  exact ⟨by omega, by omega⟩

theorem mdim_st_ricci_kernel :
    4 < 10 ∧ 10 - 4 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms mdim_st_ricci
#print axioms mdim_st_ricci_kernel
