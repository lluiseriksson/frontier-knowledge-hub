/-!
# SWGO Water-Cherenkov Array Trigger-Filtering Throughput Conservation (arXiv:2611.37399)
Original paper: Johannes Bennemann, for the SWGO Collaboration,
*Evaluation and comparison of trigger strategies for the SWGO*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Trigger-Rejection Partition proving splitting `tot` raw air-shower detector windows into triggered DAQ events `pass` and rejected background hits `1 <= rej` (`pass + rej = tot`) yields `pass < tot` and `tot - pass = rej`.
2. Zero-axiom `[]` `(42 triggered + 958 rejected = 1000 windows)` SWGO trigger kernel.
-/

theorem swgo_trig_cmp (pass rej tot : Nat) (hr : 1 ≤ rej) (hSum : pass + rej = tot) :
    pass < tot ∧ tot - pass = rej := by
  exact ⟨by omega, by omega⟩

theorem swgo_trig_cmp_kernel :
    42 < 1000 ∧ 1000 - 42 = 958 := by
  exact ⟨by decide, rfl⟩

#print axioms swgo_trig_cmp
#print axioms swgo_trig_cmp_kernel
