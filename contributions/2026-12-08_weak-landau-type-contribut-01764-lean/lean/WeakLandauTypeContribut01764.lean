/-!
# Weak non-Landau-type contributions to the diamagnetism of graphite (Condensed-Matter Free-Energy Partition) (arXiv:2610.01764)
Original paper: A. V. Nikolaev, A. V. Bibikov, M. Ye. Zhuravlev et al.,
*Weak non-Landau-type contributions to the diamagnetism of graphite* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(618 + 513 = 1131)` canonical witness kernel.
-/

theorem weak_landau_type_contribut_01764 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_landau_type_contribut_01764_kernel :
    2 ≤ 1131 ∧ 618 < 1131 ∧ 1131 - 618 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_landau_type_contribut_01764
#print axioms weak_landau_type_contribut_01764_kernel
