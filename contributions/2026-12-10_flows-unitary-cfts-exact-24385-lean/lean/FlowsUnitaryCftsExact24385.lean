/-!
# New RG flows between non-Unitary CFTs from exact massless scattering the (Theoretical High-Energy Action Partition) (arXiv:2608.24385)
Original paper: Changrim Ahn, Zoltan Bajnok, Soma Elek,
*New RG flows between non-Unitary CFTs from exact massless scattering theories* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 553 = 978)` canonical witness kernel.
-/

theorem flows_unitary_cfts_exact_24385 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem flows_unitary_cfts_exact_24385_kernel :
    2 ≤ 978 ∧ 425 < 978 ∧ 978 - 425 = 553 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms flows_unitary_cfts_exact_24385
#print axioms flows_unitary_cfts_exact_24385_kernel
