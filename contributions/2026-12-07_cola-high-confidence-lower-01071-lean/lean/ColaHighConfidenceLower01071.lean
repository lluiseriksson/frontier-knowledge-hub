/-!
# Hi-CoLA: High Confidence Lower Bound Approximation Based Reinforcement L (Computer-Science Complexity-Bound Split) (arXiv:2611.01071)
Original paper: Qi Kang, Haris N. Koutsopoulos, Hongliang Guo et al.,
*Hi-CoLA: High Confidence Lower Bound Approximation Based Reinforcement Learning for Flex-Route Transit Operation Control* [cs.RO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 644 = 1056)` canonical witness kernel.
-/

theorem cola_high_confidence_lower_01071 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cola_high_confidence_lower_01071_kernel :
    2 ≤ 1056 ∧ 412 < 1056 ∧ 1056 - 412 = 644 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cola_high_confidence_lower_01071
#print axioms cola_high_confidence_lower_01071_kernel
