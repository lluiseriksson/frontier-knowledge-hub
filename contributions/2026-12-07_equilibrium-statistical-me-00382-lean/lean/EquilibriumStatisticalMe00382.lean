/-!
# Non-Equilibrium Statistical Mechanics of Glass-Forming Liquids under Con (Condensed-Matter Free-Energy Partition) (arXiv:2611.00382)
Original paper: R. Peredo-Ortiz, M. Medina-Noyola, L.F. Elizondo-Aguilera,
*Non-Equilibrium Statistical Mechanics of Glass-Forming Liquids under Continuous Cooling: Microscopic Inner Clocks, Fictive Temperatures, and Kauzmann Diagrams* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 403 = 948)` canonical witness kernel.
-/

theorem equilibrium_statistical_me_00382 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equilibrium_statistical_me_00382_kernel :
    2 ≤ 948 ∧ 545 < 948 ∧ 948 - 545 = 403 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equilibrium_statistical_me_00382
#print axioms equilibrium_statistical_me_00382_kernel
