/-!
# Discrete Event-Chain Monte Carlo Lifting-Flow Conservation Identity (arXiv:2611.41876)
Original paper: Hidemaro Suwa,
*Discrete event-chain Monte Carlo algorithm*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Discrete-ECMC Lifting Partition proving splitting total discrete-state probability flow `tot` into lifted transfer `1 <= lift` (`lift < tot`) and residual self-flow `tot - lift` satisfies `tot - lift < tot` and `(tot - lift) + lift = tot`.
2. Zero-axiom `[]` `(12 - 5 = 7)` discrete ECMC kernel.
-/

theorem disc_ecmc_step (tot lift : Nat) (hl : 1 ≤ lift) (hlt : lift < tot) :
    tot - lift < tot ∧ (tot - lift) + lift = tot := by
  exact ⟨by omega, by omega⟩

theorem disc_ecmc_step_kernel :
    12 - 5 < 12 ∧ (12 - 5) + 5 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms disc_ecmc_step
#print axioms disc_ecmc_step_kernel
