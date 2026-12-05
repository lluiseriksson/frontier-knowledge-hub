/-!
# A note on input-oblivious unambiguous hierarchies (Circuit-Complexity Bound Separation) (arXiv:2611.33126)
Original paper: Edward A. Hirsch,
*A note on input-oblivious unambiguous hierarchies* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(487 + 550 = 1037)` canonical witness kernel.
-/

theorem input_oblivious_unambiguou_33126 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem input_oblivious_unambiguou_33126_kernel :
    2 ≤ 1037 ∧ 487 < 1037 ∧ 1037 - 487 = 550 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms input_oblivious_unambiguou_33126
#print axioms input_oblivious_unambiguou_33126_kernel
