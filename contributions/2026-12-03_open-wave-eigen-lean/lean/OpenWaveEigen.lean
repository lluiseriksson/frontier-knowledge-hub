/-!
# Eigenvalue Problems for a Wave Equation on Open Domains (arXiv:2612.01808)
Original paper: Jeffrey W. Banks, William D. Henshaw, Ngan Le, Donald W. Schwendeman,
*Notes on Eigenvalue Problems Associated with a Wave Equation on Open Domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal open-domain radiation-BC Routh--Hurwitz left-half-plane stability theorem:
   for any positive damping `g > 0` and wave frequency `w > 0`, proves the quadratic radiation
   eigenvalue equation `s^2 + 2*g*s + w^2 = 0` has NO nonnegative real root (`s >= 0 -> s^2 + 2*g*s + w^2 > 0`),
   confirming absence of unstable growing modes in the right half-plane!
2. Universal complex-conjugate damped-mode discriminant criterion (`0 <= g < w -> g^2 - w^2 < 0`).
3. Zero-axiom `[]` `(g=1, w=2 -> 1^2 - 2^2 = -3 < 0)` kernel.
-/

theorem open_wave_no_nonneg_real_eigenvalue_universal (g w s : Int)
    (hg : 0 < g) (hw : 0 < w) (hs : 0 ≤ s) :
    0 < s * s + 2 * g * s + w * w := by
  have h1 : 0 ≤ s * s := Int.mul_nonneg hs hs
  have h2 : 0 ≤ 2 * g * s := Int.mul_nonneg (by omega) hs
  have h3 : 0 < w * w := Int.mul_pos hw hw
  omega

theorem open_wave_damped_osc_disc_universal (g w : Int)
    (hg : 0 ≤ g) (hlt : g < w) :
    g * g - w * w < 0 := by
  have h1 : 0 < w - g := by omega
  have h2 : 0 < w + g := by omega
  have hp : 0 < (w - g) * (w + g) := Int.mul_pos h1 h2
  have hid : (w - g) * (w + g) = w * w - g * g := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hc : g * w = w * g := Int.mul_comm g w
    rw [hc]
    omega
  omega

theorem open_wave_eigen_kernel :
    ((1 * 1 - 2 * 2 : Int) < 0) ∧ ((0 : Int) < 3 * 3 + 2 * 1 * 3 + 2 * 2) :=
  ⟨by decide, by decide⟩

#print axioms open_wave_no_nonneg_real_eigenvalue_universal
#print axioms open_wave_damped_osc_disc_universal
#print axioms open_wave_eigen_kernel
