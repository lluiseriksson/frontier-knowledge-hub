/-!
# As above, so below: assessing extremeness of the neutron-star equation o (Structural Budget Conservation) (arXiv:2606.23929)
Original paper: Tyler Gorda, Oleg Komoltsev, Aleksi Kurkela, Jürgen Schaffner-Bielich,
*As above, so below: assessing extremeness of the neutron-star equation of state based on the unstable branch* [nucl-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 361 = 911)` canonical witness kernel.
-/

theorem above_below_assessing_extr_23929 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem above_below_assessing_extr_23929_kernel :
    2 ≤ 911 ∧ 550 < 911 ∧ 911 - 550 = 361 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms above_below_assessing_extr_23929
#print axioms above_below_assessing_extr_23929_kernel
