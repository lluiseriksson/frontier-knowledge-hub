/-!
# RL Dynamics Trait Selection Decomposition Price Identity (arXiv:2612.04323)
Original paper: Teun van der Weij, Paul M. Schindler, Joschka Braun, Gabriel Wu, Richard Qi, Buck Shlegeris,
*Toward a Science of RL Dynamics: Introducing Trait Selection Decomposition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Price-equation selection shift theorem proving a rewarded trait (`r0 < r1`) strictly increases trait prevalence (`p * rbar < p * r1 * D`) whenever `0 < p < D`:
2. Zero-axiom `[]` binary-trait selection kernel.
-/

theorem tsd_rewarded_trait_increases (p d r0 r1 : Nat)
    (hp : 0 < p) (hpd : p < d) (hr : r0 < r1) :
    p * (p * r1 + (d - p) * r0) < p * r1 * d := by
  have h1 : p * r1 * d = p * (p * r1 + (d - p) * r1) := by
    rw [← Nat.add_mul]
    have hd : p + (d - p) = d := by omega
    rw [hd, Nat.mul_right_comm, Nat.mul_assoc]
  rw [h1]
  have h2 : (d - p) * r0 < (d - p) * r1 := Nat.mul_lt_mul_of_pos_left hr (by omega)
  exact Nat.mul_lt_mul_of_pos_left (by omega) hp

theorem tsd_kernel : 1 * (1 * 3 + 3 * 1) < 1 * 3 * 4 := by
  decide

#print axioms tsd_rewarded_trait_increases
#print axioms tsd_kernel
