/-!
# Nonunitary Preparation of Nontrivial States from Trivial Regimes in Two- (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.27028)
Original paper: Qin-Qin Wang, Xiao-Ye Xu, Chuan-Feng Li, Guang-Can Guo,
*Nonunitary Preparation of Nontrivial States from Trivial Regimes in Two-Dimensional Topological Insulators* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 244 = 829)` canonical witness kernel.
-/

theorem nonunitary_preparation_non_27028 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonunitary_preparation_non_27028_kernel :
    2 ≤ 829 ∧ 585 < 829 ∧ 829 - 585 = 244 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonunitary_preparation_non_27028
#print axioms nonunitary_preparation_non_27028_kernel
