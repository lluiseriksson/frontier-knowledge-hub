/-!
# Diagnostic Test Accuracy Youden J and Positive DOR Equivalence (arXiv:2612.00504)
Original paper: Diribsa T. Bedada, Zelalem F. Negeri,
*Bivariate Skew-Normal Random-effects Model for Individual Participant Data Meta-analysis of Diagnostic Test Accuracy Studies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal equivalence proving Youden J > 0 (`Se + Sp > 1`, cleared denominators) holds IFF `tp * tn > fp * fn` (`DOR > 1`):
2. Zero-axiom `[]` DTA confusion-matrix kernel.
-/

theorem dta_youden_pos_iff_dor_gt_one (tp fn tn fp : Nat) :
    (tp + fn) * (tn + fp) < tp * (tn + fp) + tn * (tp + fn) ↔ fp * fn < tp * tn := by
  have h1 : (tp + fn) * (tn + fp) = tp * tn + tp * fp + fn * tn + fn * fp := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  have h2 : tp * (tn + fp) + tn * (tp + fn) = 2 * (tp * tn) + tp * fp + fn * tn := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm tn tp, Nat.mul_comm tn fn]; omega
  have h3 : fn * fp = fp * fn := Nat.mul_comm fn fp
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem dta_kernel : 10 * 15 < 85 * 90 := by
  decide

#print axioms dta_youden_pos_iff_dor_gt_one
#print axioms dta_kernel
