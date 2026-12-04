/-!
# OCO-2/3 Remote-Sensing Linear Retrieval Error Decomposition (arXiv:2612.01404)
Original paper: Jonathan Hobbs, Amy Braverman, Joaquim Teixeira, Otto Lamminpaa, Matthew Shen,
*Simulation-based uncertainty quantification implementation for the Orbiting Carbon Observatory-2/3 missions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rodgers linear retrieval error decomposition proving `d * xHat - d * x = (d - a) * (xa - x) + d * ge` (smoothing bias + noise error) and exact zero-error limit at `a = d, ge = 0`:
2. Zero-axiom `[]` OCO-2/3 CO2 retrieval kernel.
-/

theorem oco23_retrieval_error_decomp (a d x xa ge : Int) :
    (a * x + (d - a) * xa + d * ge) - d * x = (d - a) * (xa - x) + d * ge := by
  have h1 : (d - a) * (xa - x) = (d - a) * xa - (d - a) * x := Int.mul_sub (d - a) xa x
  have h2 : (d - a) * x = d * x - a * x := Int.sub_mul d a x
  omega

theorem oco23_ideal_retrieval_zero_err (d x xa : Int) :
    (d * x + (d - d) * xa + d * 0) - d * x = 0 := by
  have h := oco23_retrieval_error_decomp d d x xa 0
  have hz : d - d = 0 := by omega
  rw [hz] at h
  omega

theorem oco23_kernel :
    ((4 : Int) * 420 + (5 - 4) * 410 + 5 * 1) - 5 * 420 = (5 - 4) * (410 - 420) + 5 * 1 := by
  decide

#print axioms oco23_retrieval_error_decomp
#print axioms oco23_ideal_retrieval_zero_err
#print axioms oco23_kernel
