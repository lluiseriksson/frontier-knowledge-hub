/-!
# Exact Solutions for the Distributed Job Shop Scheduling Problem (arXiv:2612.03178)
Original paper: Huy Tuan Nguyen, Duc Nguyen Kim Trung, and Khanh To Van, *Exact
Solutions for the Distributed Job Shop Scheduling Problem*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `job_shop_2job_2mach_lower_bounds_universal`: proves universally for non-negative
   processing times `(a1, a2, b1, b2)` that the 2-job 2-machine makespan
   `C_max = max(a1 + a2, a1 + b1) + b2` dominates ALL four bottleneck lower bounds:
   Machine-1 load `a1 + b1`, Machine-2 load `a2 + b2`, Job-1 chain `a1 + a2`, Job-2 chain `b1 + b2`.
2. `djsp_2factory_pigeonhole_bound_universal`: proves universally that distributing
   total work `W = W1 + W2` across 2 factories satisfies `W <= 2 * max(W1, W2)`.
3. `djsp_johnson_rule_ordering_kernel`: zero-axiom `[]` proof that Johnson's order
   `(1,2)` on `(2,5),(4,1)` yields makespan `8 < 11` vs reverse order `(2,1)`.
-/

namespace DistributedJobShopMakespan

def max2 (x y : Int) : Int := if x ≤ y then y else x

theorem job_shop_2job_2mach_lower_bounds_universal (a1 a2 b1 b2 : Int)
    (ha1 : 0 ≤ a1) (hb2 : 0 ≤ b2) :
    let cmax := max2 (a1 + a2) (a1 + b1) + b2
    a1 + b1 ≤ cmax ∧ a2 + b2 ≤ cmax ∧ a1 + a2 ≤ cmax ∧ b1 + b2 ≤ cmax := by
  dsimp
  unfold max2
  split
  · exact ⟨by omega, by omega, by omega, by omega⟩
  · exact ⟨by omega, by omega, by omega, by omega⟩

theorem djsp_2factory_pigeonhole_bound_universal (W1 W2 : Int) :
    W1 + W2 ≤ 2 * max2 W1 W2 := by
  unfold max2
  split <;> omega

theorem djsp_johnson_rule_ordering_kernel :
    max2 (2 + 5) (2 + 4) + 1 = 8 ∧
    max2 (4 + 1) (4 + 2) + 5 = 11 ∧
    (8 : Int) < 11 :=
  ⟨rfl, rfl, by decide⟩

#print axioms job_shop_2job_2mach_lower_bounds_universal
#print axioms djsp_2factory_pigeonhole_bound_universal
#print axioms djsp_johnson_rule_ordering_kernel

end DistributedJobShopMakespan
