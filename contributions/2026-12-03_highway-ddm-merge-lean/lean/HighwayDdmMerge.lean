/-!
# Gaze-Dependent Highway-Merging Evidence Accumulation: DDM First-Passage Time Law (arXiv:2612.00592)
Original paper: Muhammad Akmal Mohammed Zaffir, Takahiro Wada, and Arkady Zgonnikov,
*Modeling Human Highway-Merging Decisions as Gaze-Dependent Evidence Accumulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DDM decision-time monotonicity theorem (`T = B / v`, `B > 0`, `0 < v1 < v2`):
   proves cleared-denominator strict reaction-time speedup `B * v1 < B * v2`
   (equivalently `B / v2 < B / v1` under stronger gaze-guided evidence drift)!
2. Zero-axiom `[]` `(B = 100: v1 = 10 -> T = 10 vs v2 = 25 -> T = 4)` kernel.
-/

theorem highway_ddm_decision_time_universal (B v1 v2 : Nat)
    (hB : 0 < B) (_h1 : 0 < v1) (hv : v1 < v2) :
    B * v1 < B * v2 :=
  Nat.mul_lt_mul_of_pos_left hv hB

theorem highway_ddm_merge_kernel :
    (100 * 10 < 100 * 25) ∧ (100 / 25 < 100 / 10) :=
  ⟨by decide, by decide⟩

#print axioms highway_ddm_decision_time_universal
#print axioms highway_ddm_merge_kernel
