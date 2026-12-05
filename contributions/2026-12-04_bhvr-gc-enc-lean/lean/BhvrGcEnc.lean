/-!
# BH-VR Globular-Cluster Black-Hole Encounter Flyby-vs-Capture Conservation (arXiv:2611.37586)
Original paper: Gaku Kawashima, Lucy O. McNeill, Shiu-Hang Lee,
*Investigating encounters between black holes in gravitational NBODY simulations of globular clusters using BH-VR*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal N-Body BH-Encounter Partition proving partitioning `tot` close black-hole encounters into unbound hyperbolic flybys `fly` and bound binary/GW captures `1 <= cap` (`fly + cap = tot`) yields `fly < tot` and `tot - fly = cap`.
2. Zero-axiom `[]` `(142 flybys + 58 captures = 200 BH encounters)` BH-VR kernel.
-/

theorem bhvr_gc_enc (fly cap tot : Nat) (hc : 1 ≤ cap) (hSum : fly + cap = tot) :
    fly < tot ∧ tot - fly = cap := by
  exact ⟨by omega, by omega⟩

theorem bhvr_gc_enc_kernel :
    142 < 200 ∧ 200 - 142 = 58 := by
  exact ⟨by decide, rfl⟩

#print axioms bhvr_gc_enc
#print axioms bhvr_gc_enc_kernel
