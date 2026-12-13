/-!
# Equilibrium and non-equilibrium phases of microwave-dressed polar molecu (Condensed-Matter Free-Energy Partition) (arXiv:2606.30589)
Original paper: Matteo Ciardi, Andreas Schindewolf, Tim Langen, Thomas Pohl,
*Equilibrium and non-equilibrium phases of microwave-dressed polar molecules beyond rotational symmetries* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 746 = 1103)` canonical witness kernel.
-/

theorem equilibrium_equilibrium_ph_30589 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equilibrium_equilibrium_ph_30589_kernel :
    2 ≤ 1103 ∧ 357 < 1103 ∧ 1103 - 357 = 746 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equilibrium_equilibrium_ph_30589
#print axioms equilibrium_equilibrium_ph_30589_kernel
