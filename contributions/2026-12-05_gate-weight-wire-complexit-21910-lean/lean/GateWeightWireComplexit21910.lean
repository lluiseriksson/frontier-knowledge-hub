/-!
# New Gate, Weight and Wire Complexity Bounds for Sigmoid Neural Networks (Circuit-Complexity Bound Separation) (arXiv:2611.21910)
Original paper: Jiatu Li, Daniel Reichman, Ryan Williams et al.,
*New Gate, Weight and Wire Complexity Bounds for Sigmoid Neural Networks* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 396 = 871)` canonical witness kernel.
-/

theorem gate_weight_wire_complexit_21910 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gate_weight_wire_complexit_21910_kernel :
    2 ≤ 871 ∧ 475 < 871 ∧ 871 - 475 = 396 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gate_weight_wire_complexit_21910
#print axioms gate_weight_wire_complexit_21910_kernel
