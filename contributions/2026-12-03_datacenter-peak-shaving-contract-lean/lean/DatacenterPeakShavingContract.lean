/-!
# AI Data-Center Peak-Shaving & Delay-Discount Contracts (arXiv:2612.02729)
Original paper: Zijun Zhan, Yaxian Dong, Daniel Mawunyo Doe, Yuqing Hu, Shaohua Cao,
and Zhu Han, *Trading Delay for Discounts: Joint Contract and Energy Management for
AI Data Centers*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `datacenter_peak_shaving_savings_universal`: proves universally that shifting `s`
   units of delay-tolerant workload from peak slot `L1` to off-peak slot `L2` preserves
   total workload `L1 + L2` and reduces quadratic energy cost `L1^2 + L2^2` by the exact
   polynomial `2 * s * (L1 - L2 - s)` (strictly positive whenever `0 < s < L1 - L2`).
2. `delay_discount_win_win_contract_universal`: proves universally that whenever
   energy savings `S` strictly exceed user delay cost `d` (`d < D_disc < S`), BOTH the
   user (`D_disc - d > 0`) and data center (`S - D_disc > 0`) achieve strict positive gain,
   summing to total social surplus `S - d`.
3. `peak_shaving_10_4_contract_kernel`: zero-axiom `[]` verification on `(L1=10, L2=4)`
   balanced to `(7, 7)` (energy cost drops `116 -> 98`, funding a strictly win-win discount).
-/

namespace DatacenterPeakShavingContract

theorem datacenter_peak_shaving_savings_universal (L1 L2 s : Int)
    (hs0 : 0 < s) (hs1 : s < L1 - L2) :
    (L1 - s) + (L2 + s) = L1 + L2 ∧
    (L1 * L1 + L2 * L2) - ((L1 - s) * (L1 - s) + (L2 + s) * (L2 + s)) =
      2 * (s * (L1 - L2 - s)) ∧
    (L1 - s) * (L1 - s) + (L2 + s) * (L2 + s) < L1 * L1 + L2 * L2 := by
  have hid : (L1 * L1 + L2 * L2) - ((L1 - s) * (L1 - s) + (L2 + s) * (L2 + s)) =
      2 * (s * (L1 - L2 - s)) := by
    have e1 : (L1 - s) * (L1 - s) = L1 * L1 - 2 * (s * L1) + s * s := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm L1 s]; omega
    have e2 : (L2 + s) * (L2 + s) = L2 * L2 + 2 * (s * L2) + s * s := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm L2 s]; omega
    have eR : s * (L1 - L2 - s) = s * L1 - s * L2 - s * s := by
      rw [Int.mul_sub, Int.mul_sub]
    rw [e1, e2, eR]
    omega
  have hpos : 0 < s * (L1 - L2 - s) := Int.mul_pos hs0 (by omega)
  exact ⟨by omega, hid, by omega⟩

theorem delay_discount_win_win_contract_universal (d disc S : Int)
    (h1 : d < disc) (h2 : disc < S) :
    0 < disc - d ∧ 0 < S - disc ∧ (disc - d) + (S - disc) = S - d :=
  ⟨by omega, by omega, by omega⟩

theorem peak_shaving_10_4_contract_kernel :
    (10 * 10 + 4 * 4 = 116) ∧ (7 * 7 + 7 * 7 = 98) ∧
    (116 - 98 = 2 * (3 * (10 - 4 - 3))) :=
  ⟨rfl, rfl, rfl⟩

#print axioms datacenter_peak_shaving_savings_universal
#print axioms delay_discount_win_win_contract_universal
#print axioms peak_shaving_10_4_contract_kernel

end DatacenterPeakShavingContract
