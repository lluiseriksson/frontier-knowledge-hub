/-!
# Intelligence as a Resource Cognitive-Budget Allocation Conservation (arXiv:2612.04545)
Original paper: Sebastien Krier,
*Intelligence as a Resource*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cognitive-Resource Budget Conservation proving positive R&D and deployment cognitive allocations `cRnd + cDep = cTot` each strictly bound below aggregate intelligence supply `cTot`:
2. Zero-axiom `[]` `(300, 700, 1000)` intelligence-resource kernel.
-/

theorem intel_resource (cRnd cDep cTot : Nat)
    (hBal : cRnd + cDep = cTot) (h1 : 1 ≤ cRnd) (h2 : 1 ≤ cDep) :
    cRnd < cTot ∧ cDep < cTot := by
  exact ⟨by omega, by omega⟩

theorem intel_resource_kernel : 300 + 700 = 1000 ∧ 300 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms intel_resource
#print axioms intel_resource_kernel
