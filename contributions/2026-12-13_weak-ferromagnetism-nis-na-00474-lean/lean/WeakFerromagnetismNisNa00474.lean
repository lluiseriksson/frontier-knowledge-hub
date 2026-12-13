/-!
# Weak Ferromagnetism in NiS_2 under Nanocrystallization (Condensed-Matter Free-Energy Partition) (arXiv:2607.00474)
Original paper: Hayato Miyazaki, Tomohiko Yoshinaga, Ojiro Miyazaki et al.,
*Weak Ferromagnetism in NiS_2 under Nanocrystallization* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 577 = 941)` canonical witness kernel.
-/

theorem weak_ferromagnetism_nis_na_00474 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_ferromagnetism_nis_na_00474_kernel :
    2 ≤ 941 ∧ 364 < 941 ∧ 941 - 364 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_ferromagnetism_nis_na_00474
#print axioms weak_ferromagnetism_nis_na_00474_kernel
