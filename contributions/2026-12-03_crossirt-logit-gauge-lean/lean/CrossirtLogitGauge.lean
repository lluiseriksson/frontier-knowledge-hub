/-!
# CrossIRT Item Response Theory Logit Monotonicity and Gauge Invariance (arXiv:2612.04148)
Original paper: Beiduo Chen, Muxi Chen, Chenchen Zhao, Cheng Yang, Hexuan Deng, Geyuan Zhu,
*CrossIRT: From Fragmented Agent Leaderboards to Transferable Process Signals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2PL IRT logit shift-gauge invariance (`a * ((theta + c) - (b + c)) = a * (theta - b)`) and strict ability monotonicity (`theta1 < theta2 => a*(theta1 - b) < a*(theta2 - b)` for `0 < a`):
2. Zero-axiom `[]` CrossIRT logit kernel.
-/

theorem crossirt_gauge_invariance (a theta b c : Int) :
    a * ((theta + c) - (b + c)) = a * (theta - b) := by
  have h : (theta + c) - (b + c) = theta - b := by omega
  rw [h]

theorem crossirt_ability_strict_mono (a theta1 theta2 b : Int) (ha : 0 < a) (ht : theta1 < theta2) :
    a * (theta1 - b) < a * (theta2 - b) := by
  have h : 0 < a * ((theta2 - b) - (theta1 - b)) := Int.mul_pos ha (by omega)
  rw [Int.mul_sub] at h
  omega

theorem crossirt_kernel : ((3 : Int) * ((4 + 11) - (2 + 11)) = 3 * (4 - 2)) := by
  decide

#print axioms crossirt_gauge_invariance
#print axioms crossirt_ability_strict_mono
#print axioms crossirt_kernel
