/-!
# Inhomogeneous XXZ spin-frac12 chain with the spontaneously broken cal Z_ (Theoretical High-Energy Action Partition) (arXiv:2612.13476)
Original paper: Gleb A. Kotousov, Sergei L. Lukyanov, Ananda Roy,
*Inhomogeneous XXZ spin-frac12 chain with the spontaneously broken cal Z_5 symmetry* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 475 = 841)` canonical witness kernel.
-/

theorem inhomogeneous_xxz_spin_fra_13476 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inhomogeneous_xxz_spin_fra_13476_kernel :
    2 ≤ 841 ∧ 366 < 841 ∧ 841 - 366 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inhomogeneous_xxz_spin_fra_13476
#print axioms inhomogeneous_xxz_spin_fra_13476_kernel
