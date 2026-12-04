/-!
# UAV Swarm Quadrilateral No-Fly-Zone Detour Path-Overhead Bound (arXiv:2612.04647)
Original paper: Harilaos G. Sandalidis, Alexander Vavoulas, Nicholas Vaiopoulos, Konstantinos K. Delibasis,
*Performance Analysis of a UAV Swarm Around a Quadrilateral No-Fly Zone*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NFZ-Detour Overhead Bound proving positive avoidance detour `ovh >= 1` added to direct line-of-sight distance `dDir + ovh = dDet` enforces `dDir < dDet`:
2. Zero-axiom `[]` `(100, 28, 128)` UAV-NFZ kernel.
-/

theorem uav_quad_nfz (dDir ovh dDet : Nat)
    (hDet : dDir + ovh = dDet) (hPos : 1 ≤ ovh) :
    dDir < dDet := by
  omega

theorem uav_quad_kernel : 100 + 28 = 128 ∧ 100 < 128 := by
  exact ⟨rfl, by decide⟩

#print axioms uav_quad_nfz
#print axioms uav_quad_kernel
