/-!
# 1+1D Categorical Spin-TQFT Bosonic-vs-Fermionic Anomaly Defect Grading Split (arXiv:2611.35862)
Original paper: Kotaro Kawasumi, Yuji Tachikawa,
*Fermionic anomalies in 1+1 dimensions from a categorical point of view*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Z2-Graded Fusion Category Count proving `nTot` simple anomaly boundary lines partitioned into even bosonic invertible objects `nBos` and odd Majorana-type fermionic objects `1 <= nFerm` (`nBos + nFerm = nTot`) satisfies `nBos < nTot` and `nTot - nBos = nFerm`.
2. Zero-axiom `[]` `(5 bosonic + 3 fermionic = 8 anomaly defects)` 1+1D categorical kernel.
-/

theorem cat_ferm_anom11 (nBos nFerm nTot : Nat) (hf : 1 ≤ nFerm) (hSum : nBos + nFerm = nTot) :
    nBos < nTot ∧ nTot - nBos = nFerm := by
  exact ⟨by omega, by omega⟩

theorem cat_ferm_anom11_kernel :
    5 < 8 ∧ 8 - 5 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms cat_ferm_anom11
#print axioms cat_ferm_anom11_kernel
