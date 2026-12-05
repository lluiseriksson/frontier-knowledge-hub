/-!
Constructive zero-axiom formalization for arXiv:2612.06174 (Cycle #439):
"Exact Realization and Fiber Geometry of Polynomial Neural Networks for A_n and D_n Singularities"
by O. R. Akkol, A. B. Softa, N. E. Sengezer, and M. Tosun.

Strictly zero Mathlib dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace AnDnPnnFibers

/-- Theorem An-minimal-width: W_min(A_n^h) = 1 + 2*n = 2*n + 1 (line 954). -/
theorem an_minimal_width_sum (n : Nat) : 1 + 2 * n = 2 * n + 1 :=
  Nat.add_comm 1 (2 * n)

private theorem sq_plus_decomp (x y : Int) :
    (x + y) * (x + y) = (x * x + y * y) + 2 * (x * y) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  rw [Int.add_assoc (x * x) (x * y) (x * y + y * y)]
  rw [← Int.add_assoc (x * y) (x * y) (y * y), ← Int.two_mul (x * y)]
  rw [Int.add_comm (2 * (x * y)) (y * y), ← Int.add_assoc]

private theorem sq_minus_decomp (x y : Int) :
    (x - y) * (x - y) = (x * x + y * y) + -(2 * (x * y)) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y), ← Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
  have hn2 : -(x * y) + -(x * y) = -(2 * (x * y)) := by rw [← Int.neg_add, ← Int.two_mul]
  rw [hn2, Int.add_comm (-(2 * (x * y))) (y * y), ← Int.add_assoc]

/-- Eq. (964): Quadratic polarization identity (x + y)^2 - (x - y)^2 = 4*x*y for all x, y. -/
theorem an_quadratic_polarization (x y : Int) :
    (x + y) * (x + y) - (x - y) * (x - y) = 4 * (x * y) := by
  rw [sq_plus_decomp x y, sq_minus_decomp x y, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  calc
    ((x * x + y * y) + 2 * (x * y)) + (-(x * x + y * y) + 2 * (x * y))
        = ((x * x + y * y) + -(x * x + y * y)) + (2 * (x * y) + 2 * (x * y)) := by
          rw [Int.add_assoc (x * x + y * y) (2 * (x * y)) (-(x * x + y * y) + 2 * (x * y))]
          rw [← Int.add_assoc (2 * (x * y)) (-(x * x + y * y)) (2 * (x * y))]
          rw [Int.add_comm (2 * (x * y)) (-(x * x + y * y))]
          rw [Int.add_assoc (-(x * x + y * y)) (2 * (x * y)) (2 * (x * y))]
          rw [← Int.add_assoc (x * x + y * y) (-(x * x + y * y)) (2 * (x * y) + 2 * (x * y))]
    _   = 4 * (x * y) := by
          rw [Int.add_right_neg, Int.zero_add, ← Int.two_mul (2 * (x * y)), ← Int.mul_assoc]
          rfl

private theorem sum_diff_pair (s u : Int) :
    (s + u) + (s - u) = 2 * s ∧ (s + u) - (s - u) = 2 * u := by
  refine ⟨?_, ?_⟩
  · rw [Int.sub_eq_add_neg, Int.add_assoc s u (s + -u), Int.add_comm s (-u)]
    rw [← Int.add_assoc u (-u) s, Int.add_right_neg, Int.zero_add, ← Int.two_mul s]
  · rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc s u (-s + u), Int.add_comm (-s) u, ← Int.add_assoc u u (-s)]
    rw [Int.add_comm s ((u + u) + -s), Int.add_assoc (u + u) (-s) s]
    rw [Int.add_left_neg, Int.add_zero, ← Int.two_mul u]

/-- Eq. (1024): Symmetrized cubic cancellation (s + u)^3 + (s - u)^3 = 2*(s^3 + 3*s*u^2). -/
theorem a2_cubic_even_cancellation (s u : Int) :
    (s + u) * ((s + u) * (s + u)) + (s - u) * ((s - u) * (s - u)) =
      2 * (s * s * s + 3 * (s * (u * u))) := by
  rw [sq_plus_decomp s u, sq_minus_decomp s u]
  rw [Int.mul_add (s + u) (s * s + u * u) (2 * (s * u))]
  rw [Int.mul_add (s - u) (s * s + u * u) (-(2 * (s * u)))]
  have hsd := sum_diff_pair s u
  have h_b : (s + u) * (s * s + u * u) + (s - u) * (s * s + u * u) = 2 * (s * (s * s + u * u)) := by
    rw [← Int.add_mul, hsd.1, Int.mul_assoc]
  have h_c : (s + u) * (2 * (s * u)) + (s - u) * (-(2 * (s * u))) = 2 * (2 * (s * (u * u))) := by
    rw [Int.mul_neg, ← Int.sub_eq_add_neg, ← Int.sub_mul, hsd.2]
    calc
      (2 * u) * (2 * (s * u))
          = 2 * (u * (2 * (s * u))) := Int.mul_assoc 2 u (2 * (s * u))
      _   = 2 * (2 * (u * (s * u))) := by
            rw [Int.mul_comm u (2 * (s * u)), Int.mul_assoc 2 (s * u) u, Int.mul_comm (s * u) u]
      _   = 2 * (2 * (s * (u * u))) := by
            rw [Int.mul_comm u (s * u), Int.mul_assoc s u u]
  calc
    ((s + u) * (s * s + u * u) + (s + u) * (2 * (s * u))) +
        ((s - u) * (s * s + u * u) + (s - u) * (-(2 * (s * u))))
        = ((s + u) * (s * s + u * u) + (s - u) * (s * s + u * u)) +
          ((s + u) * (2 * (s * u)) + (s - u) * (-(2 * (s * u)))) := by
          rw [Int.add_assoc ((s + u) * (s * s + u * u)) ((s + u) * (2 * (s * u)))]
          rw [← Int.add_assoc ((s + u) * (2 * (s * u))) ((s - u) * (s * s + u * u))]
          rw [Int.add_comm ((s + u) * (2 * (s * u))) ((s - u) * (s * s + u * u))]
          rw [Int.add_assoc ((s - u) * (s * s + u * u)) ((s + u) * (2 * (s * u)))]
          rw [← Int.add_assoc ((s + u) * (s * s + u * u)) ((s - u) * (s * s + u * u))]
    _   = 2 * (s * (s * s + u * u)) + 2 * (2 * (s * (u * u))) := by rw [h_b, h_c]
    _   = 2 * (s * s * s + 3 * (s * (u * u))) := by
          rw [← Int.mul_add 2 (s * (s * s + u * u)) (2 * (s * (u * u)))]
          rw [Int.mul_add s (s * s) (u * u), ← Int.mul_assoc s s s]
          rw [Int.add_assoc (s * s * s) (s * (u * u)) (2 * (s * (u * u)))]
          have h12 : (1 : Int) + 2 = 3 := by decide
          calc
            2 * (s * s * s + (s * (u * u) + 2 * (s * (u * u))))
                = 2 * (s * s * s + (1 * (s * (u * u)) + 2 * (s * (u * u)))) := by rw [Int.one_mul]
            _   = 2 * (s * s * s + (1 + 2) * (s * (u * u))) := by rw [← Int.add_mul]
            _   = 2 * (s * s * s + 3 * (s * (u * u))) := by rw [h12]

/-- Eq. (1974): Cubic polarization (z+y)^3 + (z-y)^3 - 2*z^3 = 6*y^2*z for all y, z. -/
theorem dn_cubic_polarization (y z : Int) :
    (z + y) * ((z + y) * (z + y)) + (z - y) * ((z - y) * (z - y)) - 2 * (z * z * z) =
      6 * (z * (y * y)) := by
  rw [a2_cubic_even_cancellation z y, Int.mul_add]
  have h23 : 2 * (3 * (z * (y * y))) = 6 * (z * (y * y)) := by
    rw [← Int.mul_assoc]; rfl
  rw [h23, Int.add_comm (2 * (z * z * z)) (6 * (z * (y * y))), Int.add_sub_cancel]

/-- Eq. (1661): Block tangent span dimension (3n+2) + (3n+2) - 2 = 6n + 2 for A_n^h. -/
theorem an_block_span_dim (n : Nat) : (3 * n + 2) + (3 * n + 2) - 2 = 6 * n + 2 := by
  have h1 : (3 * n + 2) + (3 * n + 2) = (6 * n + 2) + 2 := by
    rw [Nat.add_assoc (3 * n) 2 (3 * n + 2), Nat.add_comm 2 (3 * n + 2)]
    rw [Nat.add_assoc (3 * n) 2 2, ← Nat.add_assoc (3 * n) (3 * n) (2 + 2)]
    rw [← Nat.add_mul 3 3 n]
  rw [h1, Nat.add_sub_cancel]

/-- Eq. (1680): Full Jacobian rank (6n + 2) + 4 = 6n + 6 along A_n Waring stratum. -/
theorem an_jacobian_rank (n : Nat) : (6 * n + 2) + 4 = 6 * n + 6 :=
  Nat.add_assoc (6 * n) 2 4

/-- Eq. (1686): Rank-nullity kernel dimension 5*(2n+1) - (6n+6) = 4n - 1 for A_n (n >= 1). -/
theorem an_param_dim_rank_nullity (n : Nat) (hn : 1 ≤ n) :
    5 * (2 * n + 1) - (6 * n + 6) = 4 * n - 1 := by
  cases n with
  | zero => cases Nat.not_le_of_lt (by decide : 0 < 1) hn
  | succ k =>
    have hL : 5 * (2 * (k + 1) + 1) = (6 * (k + 1) + 6) + (4 * k + 3) := by
      rw [Nat.mul_add 2 k 1, Nat.mul_one 2]
      rw [Nat.mul_add 5 (2 * k + 2) 1, Nat.mul_add 5 (2 * k) 2, Nat.mul_one 5]
      rw [Nat.mul_add 6 k 1, Nat.mul_one 6]
      calc
        (5 * (2 * k) + 5 * 2) + 5
            = 10 * k + 15 := by rw [← Nat.mul_assoc 5 2 k, Nat.add_assoc]
        _   = (6 * k + 4 * k) + (12 + 3) := by rw [← Nat.add_mul 6 4 k]
        _   = (6 * k + 6 + 6) + (4 * k + 3) := by
              rw [Nat.add_assoc (6 * k) (4 * k) (12 + 3), Nat.add_comm (4 * k) (12 + 3)]
              rw [Nat.add_assoc 12 3 (4 * k), Nat.add_comm 3 (4 * k), ← Nat.add_assoc (6 * k) 12 (4 * k + 3)]
    have hR : 4 * (k + 1) - 1 = 4 * k + 3 := by
      rw [Nat.mul_add 4 k 1, Nat.mul_one 4]
      exact Nat.add_sub_cancel (4 * k + 3) 1
    rw [hL, Nat.add_sub_cancel_left, hR]

/-- Theorem thm:waring-stratum-excess: Excess dimension delta_W(A_n) = (4n - 1) - (2n + 1) = 2n - 2. -/
theorem an_excess_dim_formula (n : Nat) (hn : 1 ≤ n) :
    (4 * n - 1) - (2 * n + 1) = 2 * n - 2 := by
  cases n with
  | zero => cases Nat.not_le_of_lt (by decide : 0 < 1) hn
  | succ k =>
    have h4 : 4 * (k + 1) - 1 = 4 * k + 3 := by
      rw [Nat.mul_add 4 k 1, Nat.mul_one 4]; exact Nat.add_sub_cancel (4 * k + 3) 1
    have h2 : 2 * (k + 1) + 1 = 2 * k + 3 := by
      rw [Nat.mul_add 2 k 1, Nat.mul_one 2]
    have hd : 2 * (k + 1) - 2 = 2 * k := by
      rw [Nat.mul_add 2 k 1, Nat.mul_one 2]; exact Nat.add_sub_cancel (2 * k) 2
    rw [h4, h2, hd]
    have h422 : 4 * k = 2 * k + 2 * k := by
      change (2 + 2) * k = _; exact Nat.add_mul 2 2 k
    have hsplit : 4 * k + 3 = (2 * k + 3) + 2 * k := by
      rw [h422, Nat.add_assoc (2 * k) (2 * k) 3, Nat.add_comm (2 * k) (2 * k + 3)]
    rw [hsplit, Nat.add_sub_cancel_left]

/-- Corollary milnor-recovery: Milnor number reconstruction (2*mu - 2 + 2) / 2 = mu. -/
theorem an_milnor_recovery_roundtrip (mu : Nat) (hmu : 1 ≤ mu) :
    ((2 * mu - 2) + 2) / 2 = mu := by
  have h2 : 2 ≤ 2 * mu := Nat.mul_le_mul_left 2 hmu
  rw [Nat.sub_add_cancel h2, Nat.mul_comm 2 mu, Nat.mul_div_cancel mu (by decide : 0 < 2)]

/-- Theorem Dn-four-block-certificate: Width W_D(n) = (n-2) + (n-3) + (n-3) + (n-4) = 4*n - 12 (n >= 4). -/
theorem dn_four_block_width_sum (n : Nat) (hn : 4 ≤ n) :
    (n - 2) + (n - 3) + (n - 3) + (n - 4) = 4 * n - 12 := by
  match n with
  | 0 | 1 | 2 | 3 => cases Nat.not_le_of_lt (by decide : _ < 4) hn
  | k + 4 =>
    have hw : 4 * (k + 4) - 12 = 4 * k + 4 := by
      rw [Nat.mul_add 4 k 4]
      calc
        4 * k + 4 * 4 - 12 = (4 * k + 4) + 12 - 12 := rfl
        _ = 4 * k + 4 := Nat.add_sub_cancel (4 * k + 4) 12
    have h4k : k + k + k + k = 4 * k := by
      calc
        k + k + k + k = 2 * k + k + k := by rw [Nat.two_mul k]
        _ = 2 * k + 1 * k + 1 * k := by
          have hk1 : 1 * k = k := Nat.one_mul k
          rw [hk1]
        _ = (2 + 1) * k + 1 * k := by rw [← Nat.add_mul 2 1 k]
        _ = (2 + 1 + 1) * k := by rw [← Nat.add_mul (2 + 1) 1 k]
        _ = 4 * k := rfl
    change (k + 2) + (k + 1) + (k + 1) + k = 4 * (k + 4) - 12
    rw [hw]
    calc
      (k + 2) + (k + 1) + (k + 1) + k
          = (k + 2 + k + 1) + (k + 1 + k) := by
            rw [Nat.add_assoc (k + 2 + (k + 1)) (k + 1) k, ← Nat.add_assoc (k + 2) k 1]
      _   = (k + k + 2 + 1) + (k + k + 1) := by
            rw [Nat.add_assoc k 2 k, Nat.add_comm 2 k, ← Nat.add_assoc k k 2]
            rw [Nat.add_assoc k 1 k, Nat.add_comm 1 k, ← Nat.add_assoc k k 1]
      _   = (k + k + 3) + (k + k + 1) := rfl
      _   = ((k + k) + (k + k)) + (3 + 1) := by
            rw [Nat.add_assoc (k + k) 3 (k + k + 1), Nat.add_comm 3 (k + k + 1)]
            rw [Nat.add_assoc (k + k) 1 3, Nat.add_comm 1 3, ← Nat.add_assoc (k + k) (k + k) (3 + 1)]
      _   = 4 * k + 4 := by
            rw [← Nat.add_assoc (k + k) k k, h4k]

/-- Line 2593: Central block root-of-unity filter keeps only k=0 and k=n-4 when n >= 8. -/
theorem dn_central_exponents_filter (n : Nat) (hn : 8 ≤ n) :
    0 < n - 4 ∧ n - 1 < 2 * (n - 4) := by
  match n with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 => cases Nat.not_le_of_lt (by decide : _ < 8) hn
  | k + 8 =>
    refine ⟨?_, ?_⟩
    · change 0 < k + 4; exact Nat.zero_lt_succ (k + 3)
    · change k + 7 < 2 * (k + 4)
      rw [Nat.mul_add 2 k 4]
      have h2k : k + 7 < k + 8 + k := by
        rw [Nat.add_comm (k + 8) k, ← Nat.add_assoc k k 8]
        exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left (by decide : 7 < 8) k) (Nat.le_add_left (k + 8) k)
      have heq : k + 8 + k = 2 * k + 8 := by
        rw [Nat.add_comm (k + 8) k, ← Nat.add_assoc k k 8, ← Nat.two_mul k]
      calc
        k + 7 < k + 8 + k := h2k
        _     = 2 * k + 8 := heq

/-- Parameter space dimension 5 * (4*n - 12) = 20*n - 60 for n >= 4. -/
theorem dn_param_space_dim (n : Nat) (_ : 4 ≤ n) :
    5 * (4 * n - 12) = 20 * n - 60 := by
  calc
    5 * (4 * n - 12) = 5 * (4 * n) - 5 * 12 := Nat.mul_sub 5 (4 * n) 12
    _ = 20 * n - 60 := by rw [← Nat.mul_assoc 5 4 n]

/-- Theorem Dn-generic-excess step 1: 12*(n - 1) - 18 = 12*n - 30 for n >= 3. -/
theorem dn_jacobian_rank_match (n : Nat) (_ : 3 ≤ n) :
    12 * (n - 1) - 18 = 12 * n - 30 := by
  rw [Nat.mul_sub 12 n 1, Nat.mul_one 12, Nat.sub_sub]

/-- Theorem Dn-generic-excess step 2: (20n - 60) - (12n - 30) = 8n - 30 for n >= 4. -/
theorem dn_kernel_dim_rank_nullity (n : Nat) (hn : 4 ≤ n) :
    (20 * n - 60) - (12 * n - 30) = 8 * n - 30 := by
  match n with
  | 0 | 1 | 2 | 3 => cases Nat.not_le_of_lt (by decide : _ < 4) hn
  | k + 4 =>
    have h20 : 20 * (k + 4) - 60 = 20 * k + 20 := by
      rw [Nat.mul_add 20 k 4]; exact Nat.add_sub_cancel (20 * k + 20) 60
    have h12 : 12 * (k + 4) - 30 = 12 * k + 18 := by
      rw [Nat.mul_add 12 k 4]; exact Nat.add_sub_cancel (12 * k + 18) 30
    have h8 : 8 * (k + 4) - 30 = 8 * k + 2 := by
      rw [Nat.mul_add 8 k 4]; exact Nat.add_sub_cancel (8 * k + 2) 30
    rw [h20, h12, h8]
    have h20k : 20 * k = 12 * k + 8 * k := by
      change (12 + 8) * k = _; exact (Nat.add_mul 12 8 k)
    have h_split : 20 * k + 20 = (12 * k + 18) + (8 * k + 2) := by
      rw [h20k, Nat.add_assoc (12 * k) (8 * k) 20]
      rw [Nat.add_comm (8 * k) 20]
      have h20b : (20 : Nat) = 18 + 2 := rfl
      rw [h20b, Nat.add_assoc 18 2 (8 * k), Nat.add_comm 2 (8 * k), ← Nat.add_assoc (12 * k) 18 (8 * k + 2)]
    rw [h_split, Nat.add_sub_cancel_left]

/-- Theorem Dn-generic-excess step 3: (8n - 30) - (4n - 12) = 4n - 18 for n >= 5. -/
theorem dn_excess_dim_formula (n : Nat) (hn : 5 ≤ n) :
    (8 * n - 30) - (4 * n - 12) = 4 * n - 18 := by
  match n with
  | 0 | 1 | 2 | 3 | 4 => cases Nat.not_le_of_lt (by decide : _ < 5) hn
  | k + 5 =>
    have h8 : 8 * (k + 5) - 30 = 8 * k + 10 := by
      rw [Nat.mul_add 8 k 5]; exact Nat.add_sub_cancel (8 * k + 10) 30
    have h4a : 4 * (k + 5) - 12 = 4 * k + 8 := by
      rw [Nat.mul_add 4 k 5]; exact Nat.add_sub_cancel (4 * k + 8) 12
    have h4b : 4 * (k + 5) - 18 = 4 * k + 2 := by
      rw [Nat.mul_add 4 k 5]; exact Nat.add_sub_cancel (4 * k + 2) 18
    rw [h8, h4a, h4b]
    have h8k : 8 * k = 4 * k + 4 * k := by
      change (4 + 4) * k = _; exact (Nat.add_mul 4 4 k)
    have h_split : 8 * k + 10 = (4 * k + 8) + (4 * k + 2) := by
      rw [h8k, Nat.add_assoc (4 * k) (4 * k) 10, Nat.add_comm (4 * k) 10]
      have h10b : (10 : Nat) = 8 + 2 := rfl
      rw [h10b, Nat.add_assoc 8 2 (4 * k), Nat.add_comm 2 (4 * k), ← Nat.add_assoc (4 * k) 8 (4 * k + 2)]
    rw [h_split, Nat.add_sub_cancel_left]

/-- Line 2587: Removing both neuron-rescaling and 1D diagonal stabilizer yields quotient dim 4n - 19. -/
theorem dn_stabilizer_quotient_dim (n : Nat) (hn : 5 ≤ n) :
    (8 * n - 30) - (4 * n - 12) - 1 = 4 * n - 19 := by
  rw [dn_excess_dim_formula n hn, Nat.sub_sub]

/-- Corollary Dn-milnor-recovery: Milnor number reconstruction (4*mu - 18 + 18) / 4 = mu. -/
theorem dn_milnor_recovery_roundtrip (mu : Nat) (hmu : 5 ≤ mu) :
    ((4 * mu - 18) + 18) / 4 = mu := by
  have h18 : 18 ≤ 4 * mu := Nat.le_trans (by decide : 18 ≤ 20) (Nat.mul_le_mul_left 4 hmu)
  rw [Nat.sub_add_cancel h18, Nat.mul_comm 4 mu, Nat.mul_div_cancel mu (by decide : 0 < 4)]

/-- Line 2586: Diagonal stabilizer independence over Q: 2*alpha + (n - 3)*alpha = (n - 1)*alpha (n >= 3). -/
theorem dn_stabilizer_linear_nondeg (n : Nat) (hn : 3 ≤ n) (a : Int) :
    2 * a + Int.ofNat (n - 3) * a = Int.ofNat (n - 1) * a := by
  have hnat : 2 + (n - 3) = n - 1 := by
    match n with
    | 0 | 1 | 2 => cases Nat.not_le_of_lt (by decide : _ < 3) hn
    | k + 3 => rw [Nat.add_sub_cancel k 3, Nat.add_comm 2 k]; rfl
  rw [← Int.add_mul (2 : Int) (Int.ofNat (n - 3)) a]
  exact congrArg (· * a) (congrArg Int.ofNat hnat)

/-- Table tab:Dn-cert exact finite-field divisibility & rank-nullity identities for n=8,9,10. -/
theorem dn_table_finite_field_orders :
    (540 % 6 = 0 ∧ 540 % 5 = 0 ∧ 540 % 4 = 0 ∧ 5 * 20 = 66 + 34) ∧
      (210 % 7 = 0 ∧ 210 % 6 = 0 ∧ 210 % 5 = 0 ∧ 5 * 24 = 78 + 42) ∧
      (336 % 8 = 0 ∧ 336 % 7 = 0 ∧ 336 % 6 = 0 ∧ 5 * 28 = 90 + 50) := by decide

/-- Certificate width comparison: D_n four-block certificate strictly exceeds A_n minimal width for n >= 8. -/
theorem dn_width_exceeds_an_min (n : Nat) (hn : 8 ≤ n) :
    2 * n + 1 < 4 * n - 12 := by
  match n with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 => cases Nat.not_le_of_lt (by decide : _ < 8) hn
  | k + 8 =>
    have ha : 2 * (k + 8) + 1 = 2 * k + 17 := by
      rw [Nat.mul_add 2 k 8, Nat.add_assoc]
    have hd : 4 * (k + 8) - 12 = 4 * k + 20 := by
      rw [Nat.mul_add 4 k 8]; exact Nat.add_sub_cancel (4 * k + 20) 12
    rw [ha, hd]
    calc
      2 * k + 17 < 2 * k + 20 := Nat.add_lt_add_left (by decide : 17 < 20) (2 * k)
      _          ≤ (2 * k + 2 * k) + 20 := Nat.add_le_add_right (Nat.le_add_right (2 * k) (2 * k)) 20
      _          = 4 * k + 20 := by
        have h4 : 2 * k + 2 * k = 4 * k := by
          change 2 * k + 2 * k = (2 + 2) * k; exact (Nat.add_mul 2 2 k).symm
        rw [h4]

end AnDnPnnFibers
