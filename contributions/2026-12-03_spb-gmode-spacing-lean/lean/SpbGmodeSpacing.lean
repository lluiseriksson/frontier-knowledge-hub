/-!
# Slowly Pulsating B Stars: Asymptotic Tassoul `g`-Mode Period-Spacing Theorem (arXiv:2612.04329)
Original paper: S. De Smedt, M. Vanrespaille, C. Aerts, L. Fellay, P. Huijse, and J. De Ridder,
*Identifying a large asteroseismic sample of new slowly pulsating B stars from Gaia Data Release 4 and TESS*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tassoul asymptotic `g`-mode period-ladder theorem (`P(n) = P0 + n * Pi0`):
   for positive buoyancy period spacing `Pi0 > 0` and radial orders `n1 < n2`, proves:
   - Exact constant adjacent spacing `P(n1 + 1) - P(n1) = Pi0`,
   - Exact multi-order span `P(n2) - P(n1) = (n2 - n1) * Pi0 > 0`!
2. Zero-axiom `[]` `(P0 = 50, Pi0 = 7 -> P(1) = 57, P(11) = 127, span = 10 * 7 = 70)` kernel.
-/

def gPeriod (P0 Pi0 n : Nat) : Nat := P0 + n * Pi0

theorem tassoul_gmode_period_spacing_universal (P0 Pi0 n1 n2 : Nat)
    (hPi : 0 < Pi0) (hn : n1 < n2) :
    gPeriod P0 Pi0 (n1 + 1) - gPeriod P0 Pi0 n1 = Pi0 ∧
    gPeriod P0 Pi0 n2 - gPeriod P0 Pi0 n1 = (n2 - n1) * Pi0 ∧
    gPeriod P0 Pi0 n1 < gPeriod P0 Pi0 n2 := by
  simp only [gPeriod]
  have h1 : (n1 + 1) * Pi0 = n1 * Pi0 + Pi0 := by simp only [Nat.add_mul, Nat.one_mul]
  have h2 : n2 * Pi0 - n1 * Pi0 = (n2 - n1) * Pi0 := (Nat.mul_sub_right_distrib n2 n1 Pi0).symm
  have h3 : n1 * Pi0 < n2 * Pi0 := Nat.mul_lt_mul_of_pos_right hn hPi
  rw [h1]
  exact ⟨by omega, by omega, by omega⟩

theorem spb_gmode_spacing_kernel :
    gPeriod 50 7 1 = 57 ∧ gPeriod 50 7 11 = 127 ∧ (127 - 57 = 10 * 7) :=
  ⟨rfl, rfl, rfl⟩

#print axioms tassoul_gmode_period_spacing_universal
#print axioms spb_gmode_spacing_kernel
