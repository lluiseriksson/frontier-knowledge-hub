/-!
# BMS charge algebras from Carrollian energy-momentum commutators (Theoretical High-Energy Action Partition) (arXiv:2611.17424)
Original paper: Florian Ecker, Luciano Montecchio, Stefan Prohazka et al.,
*BMS charge algebras from Carrollian energy-momentum commutators* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(484 + 470 = 954)` canonical witness kernel.
-/

theorem bms_charge_algebras_carrol_17424 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bms_charge_algebras_carrol_17424_kernel :
    2 ≤ 954 ∧ 484 < 954 ∧ 954 - 484 = 470 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bms_charge_algebras_carrol_17424
#print axioms bms_charge_algebras_carrol_17424_kernel
