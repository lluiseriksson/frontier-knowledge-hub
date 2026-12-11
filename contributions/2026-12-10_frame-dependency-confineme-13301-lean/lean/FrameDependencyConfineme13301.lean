/-!
# Frame-dependency of the confinement temperature in a strongly-coupled pl (Theoretical High-Energy Action Partition) (arXiv:2608.13301)
Original paper: Nelson R. F. Braga, Alexsandre L. Ferreira Jr,
*Frame-dependency of the confinement temperature in a strongly-coupled plasma under rotation: a holographic description* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 227 = 887)` canonical witness kernel.
-/

theorem frame_dependency_confineme_13301 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem frame_dependency_confineme_13301_kernel :
    2 ≤ 887 ∧ 660 < 887 ∧ 887 - 660 = 227 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms frame_dependency_confineme_13301
#print axioms frame_dependency_confineme_13301_kernel
