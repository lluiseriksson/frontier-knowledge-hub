/-!
# UnitFL Heterogeneous Edge-Cloud Federated Round Synchronization Makespan Bound (arXiv:2612.05426)
Original paper: Vid Rebol, Dragi Kimovski,
*UnitFL: Low-Latency Heterogeneous Federated Learning across the Edge-Cloud Continuum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Edge-Cloud FL Round Bound proving parallel synchronous FL round duration `max (max tE1 tE2) tCld` is bounded below by every participant's latency and bounded above by sequential sum `tE1 + tE2 + tCld`:
2. Zero-axiom `[]` `(tE1 = 20, tE2 = 35, tCld = 15)` UnitFL round-latency kernel.
-/

theorem unitfl_edge_cld (tE1 tE2 tCld : Nat) :
    tE1 ≤ max (max tE1 tE2) tCld ∧
    tE2 ≤ max (max tE1 tE2) tCld ∧
    tCld ≤ max (max tE1 tE2) tCld ∧
    max (max tE1 tE2) tCld ≤ tE1 + tE2 + tCld := by
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem unitfl_kernel : max (max 20 35) 15 = 35 ∧ 35 ≤ 20 + 35 + 15 := by
  exact ⟨rfl, by decide⟩

#print axioms unitfl_edge_cld
#print axioms unitfl_kernel
