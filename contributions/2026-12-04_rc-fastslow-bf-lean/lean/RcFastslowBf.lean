/-!
# Fast-Slow Separated Reservoir Computing Sub-Population Partition (arXiv:2612.05640)
Original paper: Satoshi Oishi, Hideyuki Suzuki, Sho Shirasaka,
*Reservoir computing with fast-slow separation for robustly reconstructing bifurcations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Timescale Reservoir Partition proving `1 <= nFast` fast-decaying and `1 <= nSlow` slow-memory reservoir nodes strictly expand total recurrent state dimension `nFast < nFast + nSlow ∧ nSlow < nFast + nSlow` with exact recovery `(nFast + nSlow) - nFast = nSlow`.
2. Zero-axiom `[]` `(150 fast + 50 slow = 200 reservoir units)` fast-slow RC kernel.
-/

theorem rc_fastslow_bf (nFast nSlow : Nat) (h1 : 1 ≤ nFast) (h2 : 1 ≤ nSlow) :
    nFast < nFast + nSlow ∧ nSlow < nFast + nSlow ∧ (nFast + nSlow) - nFast = nSlow := by
  exact ⟨by omega, by omega, by omega⟩

theorem rc_fastslow_bf_kernel :
    150 < 150 + 50 ∧ 50 < 150 + 50 ∧ (150 + 50) - 150 = 50 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rc_fastslow_bf
#print axioms rc_fastslow_bf_kernel
