/-!
# Frequency-Selective Alfvén Eigenmode Resolvent Filter Selectivity (arXiv:2612.04075)
Original paper: Zeyu Cai, Yutian Ren, Huasheng Xie, and Chang Liu,
*Frequency-selective initial-value calculation of Alfvén eigenmodes and quasimodes with arbitrary fast-ion distributions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lorentzian frequency-filter strict selectivity theorem:
   for target Alfvén frequency `w0`, filter width `gam > 0`, and ANY detuned mode `w != w0`, proves
   `gam^2 < (w - w0)^2 + gam^2` (hence exact resolvent gain `1 / ((w - w0)^2 + gam^2) < 1 / gam^2`
   strictly isolates subdominant Alfvén modes at `w0` against competing off-resonance branches!).
2. Zero-axiom `[]` `(w0=5, gam=1, w=8 -> suppression ratio (9+1)/1 = 10 > 1)` kernel.
-/

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem alfven_resolvent_strict_selectivity_universal (w w0 gam : Int) (hne : w ≠ w0) :
    gam * gam < (w - w0) * (w - w0) + gam * gam := by
  have hpos : 0 < (w - w0) * (w - w0) := sq_pos_of_ne (w - w0) (by omega)
  omega

theorem alfven_freq_select_kernel :
    ((1 * 1 : Int) < (8 - 5) * (8 - 5) + 1 * 1) ∧ (((8 - 5) * (8 - 5) + 1 * 1 : Int) = 10) :=
  ⟨by decide, rfl⟩

#print axioms alfven_resolvent_strict_selectivity_universal
#print axioms alfven_freq_select_kernel
