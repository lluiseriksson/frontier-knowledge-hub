namespace HelmholtzToralEigenfunctionApprox

/-- Three-dimensional wavevector squared norm `k1^2 + k2^2 + k3^2`. -/
def waveNormSq3 (k1 k2 k3 : Int) : Int := k1 * k1 + k2 * k2 + k3 * k3

/-- Helmholtz dispersion residual `kSq - lamSq`. -/
def helmholtzDispersion (kSq lamSq : Int) : Int := kSq - lamSq

/-- Rescaled eigenvalue numerator `N * denom^2`. -/
def rescaledEig (n eigDen : Int) : Int := n * (eigDen * eigDen)

theorem waveNormSq3_nonneg (k1 k2 k3 : Int) : 0 <= waveNormSq3 k1 k2 k3 := by
  dsimp [waveNormSq3]
  have sq : ∀ x : Int, 0 <= x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (Int.add_nonneg (sq k1) (sq k2)) (sq k3)

theorem waveNormSq3_sign_invariant (k1 k2 k3 : Int) :
    waveNormSq3 (-k1) (-k2) (-k3) = waveNormSq3 k1 k2 k3 := by
  dsimp [waveNormSq3]
  rw [Int.neg_mul_neg k1 k1, Int.neg_mul_neg k2 k2, Int.neg_mul_neg k3 k3]

theorem waveNormSq3_perm_symm (k1 k2 k3 : Int) :
    waveNormSq3 k2 k1 k3 = waveNormSq3 k1 k2 k3 := by
  dsimp [waveNormSq3]
  rw [Int.add_comm (k2 * k2) (k1 * k1)]

theorem waveNormSq3_cyclic (k1 k2 k3 : Int) :
    waveNormSq3 k3 k1 k2 = waveNormSq3 k1 k2 k3 := by
  dsimp [waveNormSq3]
  rw [Int.add_comm (k3 * k3 + k1 * k1) (k2 * k2)]
  rw [Int.add_comm (k3 * k3) (k1 * k1), ← Int.add_assoc (k2 * k2) (k1 * k1) (k3 * k3)]
  rw [Int.add_comm (k2 * k2) (k1 * k1)]

theorem waveNormSq3_scale (m k1 k2 k3 : Int) :
    waveNormSq3 (m * k1) (m * k2) (m * k3) = (m * m) * waveNormSq3 k1 k2 k3 := by
  dsimp [waveNormSq3]
  have hsq : ∀ x : Int, (m * x) * (m * x) = (m * m) * (x * x) := by
    intro x
    rw [Int.mul_assoc m x (m * x), Int.mul_comm x (m * x)]
    rw [Int.mul_assoc m x x, ← Int.mul_assoc m m (x * x)]
  rw [hsq k1, hsq k2, hsq k3]
  rw [← Int.mul_add (m * m) (k1 * k1) (k2 * k2), ← Int.mul_add (m * m) (k1 * k1 + k2 * k2) (k3 * k3)]

theorem helmholtzDispersion_eigenvalue {kSq lamSq : Int} (h : kSq = lamSq) :
    helmholtzDispersion kSq lamSq = 0 := by
  dsimp [helmholtzDispersion]
  rw [h, Int.sub_self]

theorem helmholtzDispersion_antisymm (a b : Int) :
    helmholtzDispersion a b = -(helmholtzDispersion b a) := by
  dsimp [helmholtzDispersion]
  rw [Int.neg_sub]

theorem legendre_forbidden_seven : (7 : Nat) % 8 = 7 := rfl

theorem legendre_unit_shell_three : waveNormSq3 1 1 1 = 3 := rfl

theorem rescaledEig_nonneg {n eigDen : Int} (hn : 0 <= n) :
    0 <= rescaledEig n eigDen := by
  dsimp [rescaledEig]
  have hsq : 0 <= eigDen * eigDen := by
    cases Int.le_total 0 eigDen with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn2 =>
      have h0 : 0 <= -eigDen := Int.neg_nonneg.mpr hn2
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.mul_nonneg hn hsq

theorem rescaledEig_even_radius (n r : Int) :
    rescaledEig n (-r) = rescaledEig n r := by
  dsimp [rescaledEig]
  rw [Int.neg_mul_neg r r]

theorem torus_dim_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem harmonic_approx_eps_pos {eps : Int} (h : 0 < eps) : 0 < 2 * eps :=
  Int.mul_pos (by decide : (0 : Int) < 2) h

theorem eigenmode_orthogonal_dot_zero (a : Int) : a * 1 + a * (-1) = 0 := by
  rw [Int.mul_one, Int.mul_neg a 1, Int.mul_one, Int.add_right_neg]

theorem boundary_extension_radius_pos {r1 r2 : Nat} (h : r1 < r2) :
    0 < r2 - r1 := Nat.sub_pos_of_lt h

theorem helmholtz_error_monotone {e1 e2 : Int} (h : e1 <= e2) :
    0 <= e2 - e1 := Int.sub_nonneg.mpr h

theorem spherical_order_le_deg {l m : Nat} (h : m <= l) : m <= l + 1 :=
  Nat.le_trans h (Nat.le_succ l)

theorem bessel_index_advance (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem parseval_energy_sum_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem fourier_mode_count_pos {m : Nat} (hm : 1 <= m) : 0 < m * m * m :=
  Nat.mul_pos (Nat.mul_pos hm hm) hm

end HelmholtzToralEigenfunctionApprox
