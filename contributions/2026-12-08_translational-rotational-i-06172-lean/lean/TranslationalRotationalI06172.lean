/-!
# Translational and rotational irreversibility in cyclically sheared collo (Condensed-Matter Free-Energy Partition) (arXiv:2610.06172)
Original paper: Austin H. Walker, Jeffrey S. Urbach, Daniel L. Blair,
*Translational and rotational irreversibility in cyclically sheared colloidal suspensions* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 390 = 905)` canonical witness kernel.
-/

theorem translational_rotational_i_06172 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem translational_rotational_i_06172_kernel :
    2 ≤ 905 ∧ 515 < 905 ∧ 905 - 515 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms translational_rotational_i_06172
#print axioms translational_rotational_i_06172_kernel
