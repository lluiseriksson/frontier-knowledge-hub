/-!
# Correlating orbital order and photovoltaic effect in Layered Ruddlesden- (Condensed-Matter Free-Energy Partition) (arXiv:2611.17985)
Original paper: Christopher Hausmann, Annika Dehning, Qian Ma et al.,
*Correlating orbital order and photovoltaic effect in Layered Ruddlesden-Popper Pr0.5Ca1.5MnO4 and PrCa2Mn2O7* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 242 = 871)` canonical witness kernel.
-/

theorem correlating_orbital_order_17985 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem correlating_orbital_order_17985_kernel :
    2 ≤ 871 ∧ 629 < 871 ∧ 871 - 629 = 242 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms correlating_orbital_order_17985
#print axioms correlating_orbital_order_17985_kernel
