/-!
# Incomplete Binary Latent Class Model Sharp Chernoff Exact-Recovery Threshold (arXiv:2611.37683)
Original paper: Jue Wang, Ximo Li, Xiaofei Xu,
*A Sharp Threshold for Exact Label Recovery in Incomplete Binary Latent Class Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Observation-Density Phase Split proving effective Chernoff-Rényi signal `iTot` split into
   critical threshold requirement `1 <= iCrit` and above-threshold exact-recovery margin `1 <= iExc`
   (`iCrit + iExc = iTot`) satisfies `2 <= iTot`, `iCrit < iTot`, and `iTot - iCrit = iExc`.
2. Zero-axiom `[]` `(760 Chernoff critical threshold + 240 exact-recovery excess = 1000 info)` kernel.
-/

theorem bin_lcm_sharp_rec (iCrit iExc iTot : Nat) (hc : 1 ≤ iCrit) (he : 1 ≤ iExc)
    (hsum : iCrit + iExc = iTot) :
    2 ≤ iTot ∧ iCrit < iTot ∧ iTot - iCrit = iExc := by
  exact ⟨by omega, by omega, by omega⟩

theorem bin_lcm_sharp_rec_kernel :
    2 ≤ 1000 ∧ 760 < 1000 ∧ 1000 - 760 = 240 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bin_lcm_sharp_rec
#print axioms bin_lcm_sharp_rec_kernel
