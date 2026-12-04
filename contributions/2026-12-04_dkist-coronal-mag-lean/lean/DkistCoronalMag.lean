/-!
# DKIST/Cryo-NIRSP Stokes Intensity-Polarization Admissibility Law (arXiv:2612.00196)
Original paper: Soumyaranjan Dash, Thomas A. Schad,
*Thermodynamic Sensitivity of Coronal Forbidden-Line Magnetometry: DKIST/Cryo-NIRSP Spectropolarimetry and Global MHD Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stokes-vector physicality law proving any physical spectropolarimetric state (`q^2 + u^2 + v^2 <= i^2`) guarantees non-negative unpolarized residual `0 <= i^2 - (q^2 + u^2 + v^2)` and exact closure on `Int`:
2. Zero-axiom `[]` `(Q=3, U=4, V=12, I=13)` Pythagorean Stokes kernel (`3^2 + 4^2 + 12^2 = 13^2`).
-/

theorem dkist_stokes_physical (q u v i : Int) (h : q * q + u * u + v * v ≤ i * i) :
    0 ≤ i * i - (q * q + u * u + v * v) ∧
    (q * q + u * u + v * v) + (i * i - (q * q + u * u + v * v)) = i * i := by
  exact ⟨by omega, by omega⟩

theorem dkist_stokes_kernel : (3 : Int) * 3 + 4 * 4 + 12 * 12 = 13 * 13 := by
  rfl

#print axioms dkist_stokes_physical
#print axioms dkist_stokes_kernel
