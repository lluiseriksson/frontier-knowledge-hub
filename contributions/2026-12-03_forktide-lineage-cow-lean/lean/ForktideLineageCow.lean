/-!
# ForkTide: Lineage-Aware Placement for Branching Code-Agent Sandboxes (arXiv:2612.01191)
Original paper: Qibin Gu,
*ForkTide: Lineage-Aware Placement for Branching Code-Agent Sandboxes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CoW sibling co-location memory-savings identity & strict reduction theorem:
   for `k >= 2` sibling sandboxes sharing parent workspace snapshot size `P > 0` and total
   private delta `D`, co-located memory `P + D` saves exactly `(k - 1) * P > 0` over
   scattered placement `k * P + D`!
2. Zero-axiom `[]` `(k=4, P=1024, D=160 -> colocated 1184 vs scattered 4256, saving 3072)` kernel.
-/

theorem forktide_cow_savings_universal (k P D : Nat)
    (hk : 2 ≤ k) (hP : 0 < P) :
    (k * P + D) = (P + D) + (k - 1) * P ∧ (P + D) < (k * P + D) := by
  have hk1 : k = 1 + (k - 1) := by omega
  have hid : k * P = P + (k - 1) * P := by
    conv => lhs; rw [hk1]
    rw [Nat.add_mul, Nat.one_mul]
  have hpos : 0 < (k - 1) * P := Nat.mul_pos (by omega) hP
  exact ⟨by omega, by omega⟩

theorem forktide_lineage_cow_kernel :
    ((4 * 1024 + 160 : Nat) = (1024 + 160) + 3 * 1024) ∧ (1024 + 160 < 4 * 1024 + 160) :=
  ⟨rfl, by decide⟩

#print axioms forktide_cow_savings_universal
#print axioms forktide_lineage_cow_kernel
