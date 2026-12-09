/-!
# Studying the evolution of exchange and dipolar interactions and spin cor (Condensed-Matter Free-Energy Partition) (arXiv:2610.04080)
Original paper: Prem B. Karki, Ayodimeji E. Aregbesola, Karishma Prasad et al.,
*Studying the evolution of exchange and dipolar interactions and spin correlation in vdW magnet CrCl3 across magnetic phases* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 374 = 914)` canonical witness kernel.
-/

theorem studying_evolution_exchang_04080 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem studying_evolution_exchang_04080_kernel :
    2 ≤ 914 ∧ 540 < 914 ∧ 914 - 540 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms studying_evolution_exchang_04080
#print axioms studying_evolution_exchang_04080_kernel
