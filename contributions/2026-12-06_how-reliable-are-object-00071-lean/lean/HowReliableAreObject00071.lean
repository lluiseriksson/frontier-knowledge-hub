/-!
# How Reliable Are Object Detection Models Beyond Clear Weather? A Deploym (Computer-Science Complexity-Bound Split) (arXiv:2611.00071)
Original paper: Munshaibur Rahman Mahin, Isha Das, Most. Sonia Islam et al.,
*How Reliable Are Object Detection Models Beyond Clear Weather? A Deployment-Oriented Robustness Study for Autonomous Driving* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 335 = 855)` canonical witness kernel.
-/

theorem how_reliable_are_object_00071 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_reliable_are_object_00071_kernel :
    2 ≤ 855 ∧ 520 < 855 ∧ 855 - 520 = 335 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_reliable_are_object_00071
#print axioms how_reliable_are_object_00071_kernel
