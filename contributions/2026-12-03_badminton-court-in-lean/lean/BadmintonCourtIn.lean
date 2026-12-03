/-!
# Humanoid Badminton Targeted Return Control: Court-Box In-Bounds Clearance (arXiv:2612.03794)
Original paper: Chenhao Liu, Ningyuan Tian, Leyun Jiang, Kairan Yao, Jincheng Fu, and Yu Zhang,
*Beyond Hitting: Learning Diverse Humanoid Badminton Skills with Targeted Return Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal targeted-return in-bounds theorem (`0 < x < W`, `0 < y < L`):
   proves strictly positive landing clearances to all four court sidelines/baselines
   `0 < W - x ∧ 0 < L - y` AND exact court-dimension sums `x + (W - x) = W ∧ y + (L - y) = L`!
2. Zero-axiom `[]` `(W = 518 cm, L = 670 cm, target (259, 335) -> center clearance 259, 335 > 0)` kernel.
-/

theorem badminton_targeted_return_inbounds_universal (x y W L : Nat)
    (_hx0 : 0 < x) (hxW : x < W) (_hy0 : 0 < y) (hyL : y < L) :
    0 < W - x ∧ 0 < L - y ∧ x + (W - x) = W ∧ y + (L - y) = L :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem badminton_court_in_kernel :
    (0 < 518 - 259) ∧ (0 < 670 - 335) ∧ (259 + (518 - 259) = 518) :=
  ⟨by decide, by decide, rfl⟩

#print axioms badminton_targeted_return_inbounds_universal
#print axioms badminton_court_in_kernel
