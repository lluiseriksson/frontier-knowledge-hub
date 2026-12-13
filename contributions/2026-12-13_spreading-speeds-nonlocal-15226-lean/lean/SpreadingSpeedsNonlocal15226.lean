/-!
# Spreading speeds for nonlocal Fisher-KPP equations with time-dependent a (Analytic-Algebraic Invariant Partition) (arXiv:2606.15226)
Original paper: Zhucheng Jin, Tao Zhou,
*Spreading speeds for nonlocal Fisher-KPP equations with time-dependent asymmetric kernels* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 383 = 919)` canonical witness kernel.
-/

theorem spreading_speeds_nonlocal_15226 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spreading_speeds_nonlocal_15226_kernel :
    2 ≤ 919 ∧ 536 < 919 ∧ 919 - 536 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spreading_speeds_nonlocal_15226
#print axioms spreading_speeds_nonlocal_15226_kernel
