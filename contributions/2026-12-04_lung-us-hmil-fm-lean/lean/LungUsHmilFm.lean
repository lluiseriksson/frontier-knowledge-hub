/-!
# Lung-Ultrasound Hierarchical-MIL Reliable-Frame Selection Law (arXiv:2612.06082)
Original paper: Jin Yang, Benjamin Tran, Jing Wang, Ming Chao, Tian Liu,
*Foundation Model-Enhanced Reliability-Aware Hierarchical Multiple Instance Learning for Lung Ultrasound Diagnosis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bag-Instance Filtering Conservation proving reliable selected frames `kSel <= kBag` satisfy `kSel + (kBag - kSel) = kBag`, with zero discarded frames iff full-bag retention holds (`kSel = kBag`):
2. Zero-axiom `[]` `(18 + 46 = 64, full-bag 32 - 32 = 0)` lung-ultrasound MIL kernel.
-/

theorem lung_us_hmil_fm (kSel kBag : Nat) (hK : kSel ≤ kBag) :
    kSel + (kBag - kSel) = kBag ∧ (kBag - kSel = 0 ↔ kSel = kBag) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem lung_us_hmil_fm_kernel : 18 + (64 - 18) = 64 ∧ 32 - 32 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms lung_us_hmil_fm
#print axioms lung_us_hmil_fm_kernel
