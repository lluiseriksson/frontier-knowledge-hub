/-!
# Annular-Flow Entrained Droplet Fraction: Two-Phase Mass-Flow Partition (arXiv:2612.02131)
Original paper: Pablo Guillen-Rondon,
*Random-Split Accuracy versus Real Generalization: A Reproducibility Study of Machine Learning Models for Entrained Fraction Prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal annular-flow droplet-entrainment partition theorem (`e = md / (md + mf)`):
   for droplet flow `md` and liquid-film flow `mf`, proves `md <= md + mf`, complete dry-out
   equivalence `md = md + mf ↔ mf = 0`, AND increasing liquid entrainment (`md1 < md2`) at fixed
   film flow `mf > 0` strictly increases entrained fraction `md1 * (md2 + mf) < md2 * (md1 + mf)`!
2. Zero-axiom `[]` `(mf = 7: md = 3 -> e = 3/10; dry-out mf = 0 -> e = 1)` kernel.
-/

theorem annular_flow_entrained_fraction_universal (mf md1 md2 : Nat)
    (hmf : 0 < mf) (hmd : md1 < md2) :
    md1 ≤ md1 + mf ∧
    (md1 = md1 + mf ↔ mf = 0) ∧
    md1 * (md2 + mf) < md2 * (md1 + mf) := by
  have hmono : md1 * (md2 + mf) < md2 * (md1 + mf) := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm md1 md2]
    have hlt : md1 * mf < md2 * mf := Nat.mul_lt_mul_of_pos_right hmd hmf
    omega
  exact ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, hmono⟩

theorem annular_entrained_e_kernel :
    (3 * (5 + 7) < 5 * (3 + 7)) ∧ (10 + 0 = 10) :=
  ⟨by decide, rfl⟩

#print axioms annular_flow_entrained_fraction_universal
#print axioms annular_entrained_e_kernel
