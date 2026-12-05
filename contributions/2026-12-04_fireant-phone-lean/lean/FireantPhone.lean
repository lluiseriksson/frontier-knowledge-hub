/-!
# FireAnt On-Device Mobile Agent Cloud-RTT Latency Elimination (arXiv:2612.06285)
Original paper: Amir Jalalirad, Tribhuvanesh Orekondy, Aleix Torres-Camps, Alex Batlle Casellas, et al.,
*FireAnt: Efficient on-device agentic phone control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal On-Device RTT Elimination proving executing `S >= 1` UI-control steps locally eliminates positive network round-trip delay `1 <= tRtt` (`S * tLoc < S * (tLoc + tRtt)`) with exact saved latency `S * tRtt`:
2. Zero-axiom `[]` `(20 * 80 + 20 * 120 = 20 * 200 ms)` FireAnt kernel.
-/

theorem fireant_phone (S tLoc tRtt : Nat) (hS : 1 ≤ S) (hR : 1 ≤ tRtt) :
    S * tLoc < S * (tLoc + tRtt) ∧ S * tLoc + S * tRtt = S * (tLoc + tRtt) := by
  exact ⟨Nat.mul_lt_mul_of_pos_left (by omega) (by omega), (Nat.mul_add S tLoc tRtt).symm⟩

theorem fireant_phone_kernel : 20 * 80 < 20 * (80 + 120) ∧ 20 * 80 + 20 * 120 = 20 * 200 := by
  exact ⟨by decide, rfl⟩

#print axioms fireant_phone
#print axioms fireant_phone_kernel
