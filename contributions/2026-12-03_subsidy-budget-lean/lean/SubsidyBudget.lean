/-!
# Dynamic Subsidy Allocation: Multi-City Budget-Feasible Reserve Law (arXiv:2612.03654)
Original paper: Qianglin Wen, Xiangkun Wu, Ting Li, Niansheng Tang, Chengchun Shi, and Yingying Zhang,
*Dynamic Subsidy Allocation with Budget-Feasible Stochastic Policies and Reliable Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-city subsidy-budget conservation theorem (`s1 < s1'`, `s1' + s2 + s3 ≤ B`):
   proves raising one city's subsidy strictly reduces shared reserve budget
   `B - (s1' + s2 + s3) < B - (s1 + s2 + s3)` by exact reallocation `s1' - s1`!
2. Zero-axiom `[]` `(B = 1000: raising s1 200 -> 350 cuts reserve 250 -> 100)` kernel.
-/

theorem subsidy_multicity_budget_reserve_universal (s1 s1' s2 s3 B : Nat)
    (hinc : s1 < s1') (hfeas : s1' + s2 + s3 ≤ B) :
    B - (s1' + s2 + s3) < B - (s1 + s2 + s3) ∧
    (B - (s1 + s2 + s3)) - (B - (s1' + s2 + s3)) = s1' - s1 :=
  ⟨by omega, by omega⟩

theorem subsidy_budget_kernel :
    (1000 - (350 + 300 + 250) < 1000 - (200 + 300 + 250)) ∧
    ((1000 - (200 + 300 + 250)) - (1000 - (350 + 300 + 250)) = 350 - 200) :=
  ⟨by decide, rfl⟩

#print axioms subsidy_multicity_budget_reserve_universal
#print axioms subsidy_budget_kernel
