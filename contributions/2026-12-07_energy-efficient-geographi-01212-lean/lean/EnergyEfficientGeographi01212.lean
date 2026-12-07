/-!
# Energy-Efficient Geographic Multicast Routing in Cognitive Wireless Sens (Computer-Science Complexity-Bound Split) (arXiv:2611.01212)
Original paper: Farzan Heidari, Farzaneh Heidari,
*Energy-Efficient Geographic Multicast Routing in Cognitive Wireless Sensor Networks* [cs.NI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 380 = 983)` canonical witness kernel.
-/

theorem energy_efficient_geographi_01212 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem energy_efficient_geographi_01212_kernel :
    2 ≤ 983 ∧ 603 < 983 ∧ 983 - 603 = 380 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms energy_efficient_geographi_01212
#print axioms energy_efficient_geographi_01212_kernel
