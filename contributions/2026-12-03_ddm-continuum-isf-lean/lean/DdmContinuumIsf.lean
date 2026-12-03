/-!
# Extending Differential Dynamic Microscopy (DDM) to the Continuum (arXiv:2612.02045)
Original paper: Finn Dawson, Oscar de Wit, Joseph Hansell, and Pietro Cicuta,
*Extending Differential Dynamic Microscopy (DDM) to the continuum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DDM structure-function sandwich & ISF anti-monotonicity theorem:
   for signal amplitude `A > 0`, camera noise floor `B >= 0`, and intermediate scattering
   function `f = num / D` (`0 <= num <= D`), proves the cleared structure function
   `D_val = A * (D - num) + B * D` satisfies:
   - `B * D <= D_val <= (A + B) * D` (exact noise-floor to plateau bracket!),
   - Strict decorrelation monotonicity: `num2 < num1 -> D_val(num1) < D_val(num2)`!
2. Zero-axiom `[]` `(A=12, B=3, D=4: f=1 -> D=3, f=0 -> D=15)` kernel.
-/

theorem ddm_structure_fn_bracket_and_mono_universal (A B D f1 f2 : Int)
    (hA : 0 < A) (hf10 : 0 ≤ f1) (hf1D : f1 ≤ D) (hdec : f2 < f1) :
    B * D ≤ A * (D - f1) + B * D ∧
    A * (D - f1) + B * D ≤ (A + B) * D ∧
    A * (D - f1) + B * D < A * (D - f2) + B * D := by
  have h1 : 0 ≤ A * (D - f1) := Int.mul_nonneg (by omega) (by omega)
  have h2 : A * (D - f1) ≤ A * D := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  have h3 : (A + B) * D = A * D + B * D := Int.add_mul A B D
  have h4 : A * (D - f1) < A * (D - f2) := Int.mul_lt_mul_of_pos_left (by omega) hA
  exact ⟨by omega, by omega, by omega⟩

theorem ddm_continuum_isf_kernel :
    ((12 * (4 - 4) + 3 * 4 : Int) = 12) ∧ ((12 * (4 - 0) + 3 * 4 : Int) = 60) :=
  ⟨rfl, rfl⟩

#print axioms ddm_structure_fn_bracket_and_mono_universal
#print axioms ddm_continuum_isf_kernel
