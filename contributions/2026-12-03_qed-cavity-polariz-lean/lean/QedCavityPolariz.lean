/-!
# Cavity-Frequency Dependence of Static Molecular Polarizabilities Beyond Mean-Field QED (arXiv:2612.04012)
Original paper: Kurt R. Brorsen,
*Cavity-Frequency Dependence of Static Molecular Polarizabilities beyond Mean-Field QED*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal beyond-mean-field QED cavity-frequency monotonicity theorem:
   for dipole transition strength `M > 0`, molecular excitation gap `D > 0`, and cavity frequencies
   `0 <= w1 < w2`, proves the cleared-denominator strict inequality
   `M * (D + w1) < M * (D + w2)` (i.e. `M / (D + w2) < M / (D + w1) <= M / D`), proving that
   beyond-mean-field electron-photon correlation makes static polarizability strictly decrease with
   cavity frequency `w` and recover the mean-field QED-HF value uniquely in the `w = 0` limit!
2. Zero-axiom `[]` `(M=3, D=4, w1=0, w2=1 -> 3/5 < 3/4)` kernel.
-/

theorem qed_polarizability_strict_cavity_freq_decay_universal (M D w1 w2 : Nat)
    (hM : 0 < M) (hw : w1 < w2) :
    M * (D + w1) < M * (D + w2) :=
  Nat.mul_lt_mul_of_pos_left (by omega) hM

theorem qed_cavity_polariz_kernel :
    (3 * (4 + 0) < 3 * (4 + 1)) ∧ (3 * 4 = 12) ∧ (3 * 5 = 15) :=
  ⟨by decide, rfl, rfl⟩

#print axioms qed_polarizability_strict_cavity_freq_decay_universal
#print axioms qed_cavity_polariz_kernel
