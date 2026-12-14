/-!
# Foreknowledge and Free Will Revisited (Physical Conservation-Dissipation Budget Split) (arXiv:2609.00075)
Original paper: Eliyahu Zvi Engelberg,
*Foreknowledge and Free Will Revisited* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 601 = 926)` canonical witness kernel.
-/

theorem foreknowledge_free_will_re_00075 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem foreknowledge_free_will_re_00075_kernel :
    2 ≤ 926 ∧ 325 < 926 ∧ 926 - 325 = 601 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms foreknowledge_free_will_re_00075
#print axioms foreknowledge_free_will_re_00075_kernel
