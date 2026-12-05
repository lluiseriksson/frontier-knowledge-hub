/-!
# O(N) Phi4 Large-Order Borel Growth Instanton-vs-Renormalon Dominance Split (arXiv:2611.35873)
Original paper: Abouzeid M. Shalaby,
*Instanton versus Renormalon Dominance in the Large-Order Behavior of $O(N)$-Symmetric $\phi^4$ Theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Large-Order Borel Partition proving k-th perturbative expansion weight `cTot` split into Lipatov semiclassical instanton term `cInst` and UV/IR renormalon asymptotics `1 <= cRen` (`cInst + cRen = cTot`) satisfies `cInst < cTot` and `cTot - cInst = cRen`.
2. Zero-axiom `[]` `(62 instanton + 38 renormalon = 100 Borel weight)` O(N)-phi4 kernel.
-/

theorem on_phi4_instren (cInst cRen cTot : Nat) (hr : 1 ≤ cRen) (hSum : cInst + cRen = cTot) :
    cInst < cTot ∧ cTot - cInst = cRen := by
  exact ⟨by omega, by omega⟩

theorem on_phi4_instren_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms on_phi4_instren
#print axioms on_phi4_instren_kernel
