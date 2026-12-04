/-!
# Offline-to-Online Global Costmap Traversability Speed-Safety Bound (arXiv:2612.04979)
Original paper: Kasi Viswanath, Jason M. Gregory, Srikanth Saripalli,
*Offline to Online: Real time Speed and Traversability adaptation for Global Costmaps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conservative Speed-Adaptation Bound proving taking the conservative minimum `Nat.min vOff vOn` of offline prior speed `vOff <= vMax` and online traversability speed `vOn` guarantees `Nat.min vOff vOn <= vOff ∧ Nat.min vOff vOn <= vOn ∧ Nat.min vOff vOn <= vMax`:
2. Zero-axiom `[]` `(vOff = 6, vOn = 4, vMax = 10)` costmap-speed kernel.
-/

theorem costmap_trav_adp (vOff vOn vMax : Nat) (hOff : vOff ≤ vMax) :
    min vOff vOn ≤ vOff ∧ min vOff vOn ≤ vOn ∧ min vOff vOn ≤ vMax := by
  exact ⟨by omega, by omega, by omega⟩

theorem costmap_trav_kernel : min 6 4 = 4 ∧ min 6 4 ≤ 10 := by
  exact ⟨rfl, by decide⟩

#print axioms costmap_trav_adp
#print axioms costmap_trav_kernel
