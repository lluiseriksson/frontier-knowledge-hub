/-!
# CP-MOPD Consensus Multi-Expert On-Policy Distillation Lower Bound (arXiv:2612.01698)
Original paper: Qinxuan Wang, Shuo Tang, Zheyu Zhang, Yijing Yang, Han Shu, Chuang Wang,
*CP-MOPD: Consensus Policy-Guided Multimodal Multi-Expert On-Policy Distillation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-expert consensus floor proving any weighted combination of two teacher experts each achieving at least score `m` (`m <= s1`, `m <= s2`) guarantees consensus score at least `(w1 + w2) * m` (`(w1 + w2) * m <= w1 * s1 + w2 * s2`):
2. Zero-axiom `[]` `(3, 5, 80, 96, 80)` CP-MOPD kernel.
-/

theorem cpmopd_consensus_lb (w1 w2 s1 s2 m : Nat) (h1 : m ≤ s1) (h2 : m ≤ s2) :
    (w1 + w2) * m ≤ w1 * s1 + w2 * s2 := by
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_left w1 h1) (Nat.mul_le_mul_left w2 h2)

theorem cpmopd_kernel : (3 + 5) * 80 = 640 ∧ 3 * 80 + 5 * 96 = 720 := by
  exact ⟨rfl, rfl⟩

#print axioms cpmopd_consensus_lb
#print axioms cpmopd_kernel
