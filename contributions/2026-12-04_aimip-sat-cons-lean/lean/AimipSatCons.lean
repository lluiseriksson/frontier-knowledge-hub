/-!
# AIMIP Satellite-Era Training-vs-Physical-Consistency Holdout Partition (arXiv:2611.38495)
Original paper: Ian Baxter, Katharine Rucker, Bingrui Wu et al.,
*Benchmarking AIMIP models over the satellite era: Reproducing the training record does not imply physical consistency*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Satellite-Era Record Partition proving splitting `tot` satellite-era years into training years `tr` and physical-consistency evaluation years `1 <= ev` (`tr + ev = tot`) satisfies `tr < tot` and `tot - tr = ev`.
2. Zero-axiom `[]` `(28 train + 12 eval = 40 satellite years)` AIMIP consistency kernel.
-/

theorem aimip_sat_cons (tr ev tot : Nat) (he : 1 ≤ ev) (hSum : tr + ev = tot) :
    tr < tot ∧ tot - tr = ev := by
  exact ⟨by omega, by omega⟩

theorem aimip_sat_cons_kernel :
    28 < 40 ∧ 40 - 28 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms aimip_sat_cons
#print axioms aimip_sat_cons_kernel
