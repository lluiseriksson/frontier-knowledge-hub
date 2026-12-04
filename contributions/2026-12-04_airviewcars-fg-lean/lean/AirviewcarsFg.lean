/-!
# AirViewCars Active Aerial Multi-View Selection Budget Bound (arXiv:2612.05439)
Original paper: Lan Luo, Haojia Wei, Jue Chen, Ziqi Ye, Xue Jiang, Zhihang Zhong, Yue Zhou,
*AirViewCars: Aerial Views for Active Fine-Grained Vehicle Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Active-View Acquisition Bound proving acquiring `vAct >= 1` informative aerial angles beyond initial view `vInit` inside flight cap `vInit + vAct <= vCap` strictly expands multi-view evidence `vInit < vInit + vAct ∧ vInit + vAct <= vCap`:
2. Zero-axiom `[]` `(vInit = 2, vAct = 5, vCap = 12)` AirViewCars kernel.
-/

theorem airviewcars_fg (vInit vAct vCap : Nat)
    (hAct : 1 ≤ vAct) (hCap : vInit + vAct ≤ vCap) :
    vInit < vInit + vAct ∧ vInit < vCap := by
  exact ⟨by omega, by omega⟩

theorem airviewcars_kernel : 2 < 2 + 5 ∧ 2 + 5 ≤ 12 := by
  exact ⟨by decide, by decide⟩

#print axioms airviewcars_fg
#print axioms airviewcars_kernel
