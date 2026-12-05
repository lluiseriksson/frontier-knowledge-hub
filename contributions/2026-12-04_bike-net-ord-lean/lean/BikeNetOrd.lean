/-!
# Bicycle-Network Phased Link-Ordering Rollout Conservation (arXiv:2611.37605)
Original paper: Clément Sebastiao, Michael Szell,
*Ordering links in bicycle network plans*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Network-Buildout Partition proving partitioning `tot` planned bike-lane links into completed phase-1 links `built` and queued links `1 <= queued` (`built + queued = tot`) yields `built < tot` and `tot - built = queued`.
2. Zero-axiom `[]` `(18 built + 32 queued = 50 bike links)` bicycle-network kernel.
-/

theorem bike_net_ord (built queued tot : Nat) (hq : 1 ≤ queued) (hSum : built + queued = tot) :
    built < tot ∧ tot - built = queued := by
  exact ⟨by omega, by omega⟩

theorem bike_net_ord_kernel :
    18 < 50 ∧ 50 - 18 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms bike_net_ord
#print axioms bike_net_ord_kernel
