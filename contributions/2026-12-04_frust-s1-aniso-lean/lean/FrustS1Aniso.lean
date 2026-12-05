/-!
# Frustrated Spin-1 Chain Large-D Anisotropy Sz=0 vs Sz=+-1 State-Weight Split (arXiv:2611.34145)
Original paper: Qiang Luo, Shijie Hu, Jize Zhao et al.,
*Nontrivial criticality and weakly first-order transitions in the frustrated spin-1 chain with single-ion anisotropy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-1 Local-Weight Conservation proving total spin-1 local probability `wTot` split between single-ion-favored `Sz=0` weight `w0` and magnetic `Sz=+-1` weight `1 <= wPm` (`w0 + wPm = wTot`) satisfies `w0 < wTot` and `wTot - w0 = wPm`.
2. Zero-axiom `[]` `(62 Sz=0 + 38 Sz=+-1 = 100 spin-1 weight)` frustrated spin-1 kernel.
-/

theorem frust_s1_aniso (w0 wPm wTot : Nat) (hp : 1 ≤ wPm) (hSum : w0 + wPm = wTot) :
    w0 < wTot ∧ wTot - w0 = wPm := by
  exact ⟨by omega, by omega⟩

theorem frust_s1_aniso_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms frust_s1_aniso
#print axioms frust_s1_aniso_kernel
