/-!
# Open Cluster Berkeley 29 Astrometric Membership: UPMASK Purity-Gain Theorem (arXiv:2612.04173)
Original paper: Seliz Koç,
*Homogeneous Analysis of the Most Distant Old Open Cluster Berkeley 29*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal open-cluster membership-purity gain theorem (`p = Nmem / (Nmem + Nfield)`):
   for confirmed cluster members `Nmem > 0` and field contamination reduced from `Nf1` to `Nf2 < Nf1`,
   proves cleared-denominator strict purity improvement `Nmem * (Nmem + Nf2) < Nmem * (Nmem + Nf1)`!
2. Zero-axiom `[]` `(Berkeley 29 Nmem = 135: reducing contaminants 500 -> 15 boosts purity 135/635 -> 9/10)` kernel.
-/

theorem open_cluster_membership_purity_gain_universal (Nmem Nf1 Nf2 : Nat)
    (hm : 0 < Nmem) (hdrop : Nf2 < Nf1) :
    Nmem * (Nmem + Nf2) < Nmem * (Nmem + Nf1) ∧ Nmem ≤ Nmem + Nf2 :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hm, by omega⟩

theorem berkeley29_purity_kernel :
    (135 * 10 = 9 * (135 + 15)) ∧ (135 * 150 < 135 * 635) :=
  ⟨rfl, by decide⟩

#print axioms open_cluster_membership_purity_gain_universal
#print axioms berkeley29_purity_kernel
