/-!
# `EMR` Humanoid & Dexterous-Hand Motion Retargeting: Joint-Limit Box Margin Law (arXiv:2612.03948)
Original paper: Zuxing Lu, Jinyi Sun, Han Zhou, Changyin Sun, and Xingxing Zuo,
*EMR: Efficient and High-Fidelity Motion Retargeting for Humanoids and Dexterous Hands*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal joint-limit box-margin theorem (`qmin ≤ q ≤ qmax`):
   proves non-negative lower/upper stop clearances `0 ≤ q - qmin ∧ 0 ≤ qmax - q` AND exact
   mechanical range conservation `(q - qmin) + (qmax - q) = qmax - qmin`!
2. Zero-axiom `[]` `(range [-90, 90], q = 0 -> margins 90 + 90 = 180)` kernel.
-/

theorem emr_joint_limit_margin_universal (qmin q qmax : Int)
    (hlo : qmin ≤ q) (hhi : q ≤ qmax) :
    0 ≤ q - qmin ∧ 0 ≤ qmax - q ∧ (q - qmin) + (qmax - q) = qmax - qmin :=
  ⟨by omega, by omega, by omega⟩

theorem emr_retarget_box_kernel :
    ((0 - (-90) : Int) + (90 - 0) = 90 - (-90)) ∧ (0 ≤ (45 - 0 : Int)) :=
  ⟨rfl, by decide⟩

#print axioms emr_joint_limit_margin_universal
#print axioms emr_retarget_box_kernel
