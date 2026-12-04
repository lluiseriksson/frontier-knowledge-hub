/-!
# Redis on CXL Tiered DRAM-vs-CXL Weighted Latency Sandwich Bound (arXiv:2612.04788)
Original paper: Duo Zhang, Younghoon Min, Jongryool Kim,
*Where Should Your Keys Live? Metadata-Aware Placement for Redis on CXL Memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tiered-Memory Latency Sandwich proving that for DRAM hits `hDram` and CXL hits `hCxl` (`hDram + hCxl = hTot`) with `lDram <= lCxl`, total access latency satisfies `hTot * lDram <= hDram * lDram + hCxl * lCxl ∧ hDram * lDram + hCxl * lCxl <= hTot * lCxl`:
2. Zero-axiom `[]` `(70, 30, 100, 80, 220)` Redis-CXL latency kernel.
-/

theorem redis_cxl_place (hDram hCxl hTot lDram lCxl : Nat)
    (hSum : hDram + hCxl = hTot) (hLat : lDram ≤ lCxl) :
    hTot * lDram ≤ hDram * lDram + hCxl * lCxl ∧
    hDram * lDram + hCxl * lCxl ≤ hTot * lCxl := by
  have h1 : hTot * lDram = hDram * lDram + hCxl * lDram := by
    rw [← hSum, Nat.add_mul]
  have h2 : hTot * lCxl = hDram * lCxl + hCxl * lCxl := by
    rw [← hSum, Nat.add_mul]
  have hL : hCxl * lDram ≤ hCxl * lCxl := Nat.mul_le_mul_left hCxl hLat
  have hU : hDram * lDram ≤ hDram * lCxl := Nat.mul_le_mul_left hDram hLat
  exact ⟨by omega, by omega⟩

theorem redis_cxl_kernel :
    100 * 80 ≤ 70 * 80 + 30 * 220 ∧ 70 * 80 + 30 * 220 ≤ 100 * 220 := by
  exact ⟨by decide, by decide⟩

#print axioms redis_cxl_place
#print axioms redis_cxl_kernel
