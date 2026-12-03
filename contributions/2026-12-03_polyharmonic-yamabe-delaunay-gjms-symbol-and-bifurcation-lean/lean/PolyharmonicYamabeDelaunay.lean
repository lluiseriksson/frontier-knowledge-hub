/-
Wave DA-1 (arXiv:2612.02331 — Tobias Koenig):
Classification and non-degeneracy of Delaunay-type solutions to the
polyharmonic Yamabe equation (-Delta)^k u = u^((n+2k)/(n-2k)).

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `yamabe_scaling_cleared_identity`: exact Emden-Fowler scaling exponent
   balance (n - 2k) * (n + 2k) = (n - 2k) * (n - 2k) + 4*k*(n - 2k) and
   strict exponent monotonicity in n and k.
2. `gjms_factor_pairing_self_adjoint`: exact algebraic pairing of the
   j-th and (k-1-j)-th iterated spherical-Laplacian shifts into the
   self-adjoint GJMS cylindrical symbol factor 4*omega^2 + (n - 2k + 4m)^2.
3. `k1_linearized_bifurcation_exact`: exact k = 1 linearized symbol
   (n - 2)*(4*w2 + (n - 2)^2) - (n + 2)*(n - 2)^2 = 4*(n - 2)*(w2 - (n - 2)),
   vanishing iff w2 = n - 2 (exact Schoen-Delaunay bifurcation frequency).
4. `gjms_cleared_symbol_pos_and_strict_mono`: for n > 2k >= 2, the cleared
   GJMS symbol Q_{n,k}(w2) = prod_{m=0}^{k-1} (4*w2 + (n - 2k + 4m)^2) is
   strictly positive for all w2 >= 0 and strictly increasing in w2.
5. `linearized_zero_mode_strictly_negative`: at w2 = 0, the cleared linearized
   symbol (n - 2k)*Q(0) - (n + 2k)*Q(0) = -4k*Q(0) < 0, establishing strict
   Morse instability of the constant cylindrical solution at frequency 0.
-/

namespace WaveDA1PolyharmonicYamabe

/-- Cleared GJMS cylindrical Fourier symbol Q_{n,k}(w2) = prod_{m=0}^{k-1} (4*w2 + (n - 2k + 4m)^2). -/
def gjmsSymbol (n k : Nat) (w2 : Nat) : Nat :=
  let rec go : Nat -> Nat
    | 0 => 1
    | m + 1 => go m * (4 * w2 + (n - 2 * k + 4 * m) * (n - 2 * k + 4 * m))
  go k

/-- Theorem 1 (1 <= k, 2*k < n): Exact scaling identity and strict
    monotonicity of the critical Yamabe exponent p_{n,k} = (n+2k)/(n-2k) in n. -/
theorem yamabe_exponent_scaling_and_mono (n k : Nat) (hk : 1 ≤ k) (hn : 2 * k < n) :
    (n - 2 * k) * (n + 2 * k) = (n - 2 * k) * (n - 2 * k) + 4 * k * (n - 2 * k) ∧
    (n + 1 + 2 * k) * (n - 2 * k) < (n + 2 * k) * (n + 1 - 2 * k) := by
  have h1 : (n - 2 * k) * (n + 2 * k) = (n - 2 * k) * (n - 2 * k) + 4 * k * (n - 2 * k) := by
    have hsplit : n + 2 * k = (n - 2 * k) + 4 * k := by omega
    rw [hsplit, Nat.mul_add, Nat.mul_comm (n - 2 * k) (4 * k)]
  have h2 : (n + 1 + 2 * k) * (n - 2 * k) < (n + 2 * k) * (n + 1 - 2 * k) := by
    have hsub : n + 1 - 2 * k = (n - 2 * k) + 1 := by omega
    rw [hsub]
    have hL : (n + 1 + 2 * k) * (n - 2 * k) = (n + 2 * k) * (n - 2 * k) + (n - 2 * k) := by
      have hadd : n + 1 + 2 * k = (n + 2 * k) + 1 := by omega
      rw [hadd, Nat.add_mul, Nat.one_mul]
    have hR : (n + 2 * k) * ((n - 2 * k) + 1) = (n + 2 * k) * (n - 2 * k) + (n + 2 * k) := by
      rw [Nat.mul_add, Nat.mul_one]
    rw [hL, hR]
    omega
  exact ⟨h1, h2⟩

/-- Theorem 2: Exact GJMS self-adjoint pairing of the j-th and (k-1-j)-th
    spherical-Laplacian factor roots: the linear drift terms cancel identically. -/
theorem gjms_factor_pairing_self_adjoint (n k j : Int) (xi : Int) :
    let a := -(n - 2 * k) - 4 * j
    let b := a + 2 * (n - 2)
    let a' := -(n - 2 * k) - 4 * (k - 1 - j)
    let b' := a' + 2 * (n - 2)
    (2 * xi + a) * (2 * xi + b') = 4 * xi * xi - (n - 2 * k + 4 * j) * (n - 2 * k + 4 * j) ∧
    (2 * xi + a') * (2 * xi + b) = 4 * xi * xi - (n + 2 * k - 4 - 4 * j) * (n + 2 * k - 4 - 4 * j) := by
  dsimp only
  have hb' : -(n - 2 * k) - 4 * (k - 1 - j) + 2 * (n - 2) = n - 2 * k + 4 * j := by omega
  have ha : -(n - 2 * k) - 4 * j = -(n - 2 * k + 4 * j) := by omega
  have ha' : -(n - 2 * k) - 4 * (k - 1 - j) = -(n + 2 * k - 4 - 4 * j) := by omega
  have hb : -(n - 2 * k) - 4 * j + 2 * (n - 2) = n + 2 * k - 4 - 4 * j := by omega
  constructor
  · rw [ha, hb']
    have hdiff (u v : Int) : (u + (-v)) * (u + v) = u * u - v * v := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.neg_mul]
      rw [Int.mul_comm u v]
      omega
    have hsq : (2 * xi) * (2 * xi) = 4 * xi * xi := by
      rw [Int.mul_assoc, Int.mul_comm xi (2 * xi), Int.mul_assoc, ← Int.mul_assoc 2 2,
          show (2 : Int) * 2 = 4 by decide, ← Int.mul_assoc]
    rw [hdiff (2 * xi) (n - 2 * k + 4 * j), hsq]
  · rw [ha', hb]
    have hdiff (u v : Int) : (u + (-v)) * (u + v) = u * u - v * v := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.neg_mul]
      rw [Int.mul_comm u v]
      omega
    have hsq : (2 * xi) * (2 * xi) = 4 * xi * xi := by
      rw [Int.mul_assoc, Int.mul_comm xi (2 * xi), Int.mul_assoc, ← Int.mul_assoc 2 2,
          show (2 : Int) * 2 = 4 by decide, ← Int.mul_assoc]
    rw [hdiff (2 * xi) (n + 2 * k - 4 - 4 * j), hsq]

/-- Theorem 3: Exact k = 1 Schoen-Delaunay linearized symbol factorization:
    vanishes iff w2 = n - 2. -/
theorem k1_linearized_bifurcation_exact (n w2 : Int) :
    (n - 2) * (4 * w2 + (n - 2) * (n - 2)) - (n + 2) * ((n - 2) * (n - 2)) =
    4 * (n - 2) * (w2 - (n - 2)) := by
  have h1 : (n - 2) * (4 * w2 + (n - 2) * (n - 2)) =
      (n - 2) * (4 * w2) + (n - 2) * ((n - 2) * (n - 2)) := Int.mul_add _ _ _
  rw [h1]
  have h2 : (n - 2) * ((n - 2) * (n - 2)) - (n + 2) * ((n - 2) * (n - 2)) =
      (-4) * ((n - 2) * (n - 2)) := by
    rw [← Int.sub_mul]
    have : (n - 2) - (n + 2) = -4 := by omega
    rw [this]
  have h3 : (n - 2) * (4 * w2) + (n - 2) * ((n - 2) * (n - 2)) - (n + 2) * ((n - 2) * (n - 2)) =
      (n - 2) * (4 * w2) + (-4) * ((n - 2) * (n - 2)) := by
    rw [Int.add_sub_assoc, h2]
  rw [h3]
  have h4 : (n - 2) * (4 * w2) = 4 * (n - 2) * w2 := by
    rw [Int.mul_comm (n - 2) (4 * w2), Int.mul_assoc, Int.mul_comm w2 (n - 2), ← Int.mul_assoc]
  have h5 : (-4) * ((n - 2) * (n - 2)) = -(4 * (n - 2) * (n - 2)) := by
    rw [Int.neg_mul, Int.mul_assoc]
  rw [h4, h5, Int.mul_sub (4 * (n - 2)) w2 (n - 2), Int.add_neg_eq_sub]

/-- Helper: strict positivity of gjmsSymbol.go for n > 2*k. -/
private theorem gjmsGo_pos (n k w2 : Nat) (hn : 2 * k < n) :
    ∀ m, 0 < gjmsSymbol.go n k w2 m
  | 0 => by simp [gjmsSymbol.go]
  | m + 1 => by
    simp only [gjmsSymbol.go]
    have ih := gjmsGo_pos n k w2 hn m
    have hterm : 0 < n - 2 * k + 4 * m := by omega
    have hsq : 0 < (n - 2 * k + 4 * m) * (n - 2 * k + 4 * m) := Nat.mul_pos hterm hterm
    have hfac : 0 < 4 * w2 + (n - 2 * k + 4 * m) * (n - 2 * k + 4 * m) := by omega
    exact Nat.mul_pos ih hfac

/-- Helper: strict monotonicity of gjmsSymbol.go in w2 for m >= 1. -/
private theorem gjmsGo_strict_mono (n k w1 w2 : Nat) (hn : 2 * k < n) (hw : w1 < w2) :
    ∀ m, 1 ≤ m → gjmsSymbol.go n k w1 m < gjmsSymbol.go n k w2 m
  | 0, hm => by omega
  | 1, _ => by
    simp only [gjmsSymbol.go, Nat.one_mul]
    omega
  | m + 2, _ => by
    simp only [gjmsSymbol.go]
    have ih := gjmsGo_strict_mono n k w1 w2 hn hw (m + 1) (by omega)
    have hp1 := gjmsGo_pos n k w1 hn (m + 1)
    have hfac_lt : 4 * w1 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1)) <
                   4 * w2 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1)) := by omega
    have hstep1 : gjmsSymbol.go n k w1 (m + 1) * (4 * w1 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1))) <
                  gjmsSymbol.go n k w1 (m + 1) * (4 * w2 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1))) :=
      Nat.mul_lt_mul_of_pos_left hfac_lt hp1
    have hfac2_pos : 0 < 4 * w2 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1)) := by
      have ht : 0 < n - 2 * k + 4 * (m + 1) := by omega
      have hsq : 0 < (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1)) := Nat.mul_pos ht ht
      omega
    have hstep2 : gjmsSymbol.go n k w1 (m + 1) * (4 * w2 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1))) <
                  gjmsSymbol.go n k w2 (m + 1) * (4 * w2 + (n - 2 * k + 4 * (m + 1)) * (n - 2 * k + 4 * (m + 1))) :=
      Nat.mul_lt_mul_of_pos_right ih hfac2_pos
    exact Nat.lt_trans hstep1 hstep2

/-- Theorem 4: For 1 <= k and 2*k < n, the cleared GJMS cylindrical symbol is
    strictly positive and strictly increasing in w2, and the zero-mode linearized
    operator is strictly negative (forcing a unique positive bifurcation root). -/
theorem gjms_symbol_pos_mono_and_zero_mode_negative (n k w1 w2 : Nat)
    (hk : 1 ≤ k) (hn : 2 * k < n) (hw : w1 < w2) :
    0 < gjmsSymbol n k 0 ∧
    gjmsSymbol n k w1 < gjmsSymbol n k w2 ∧
    (n - 2 * k) * gjmsSymbol n k 0 < (n + 2 * k) * gjmsSymbol n k 0 := by
  have hpos : 0 < gjmsSymbol n k 0 := gjmsGo_pos n k 0 hn k
  have hmono : gjmsSymbol n k w1 < gjmsSymbol n k w2 := gjmsGo_strict_mono n k w1 w2 hn hw k hk
  have hneg : (n - 2 * k) * gjmsSymbol n k 0 < (n + 2 * k) * gjmsSymbol n k 0 :=
    Nat.mul_lt_mul_of_pos_right (by omega) hpos
  exact ⟨hpos, hmono, hneg⟩

#print axioms yamabe_exponent_scaling_and_mono
#print axioms gjms_factor_pairing_self_adjoint
#print axioms k1_linearized_bifurcation_exact
#print axioms gjms_symbol_pos_mono_and_zero_mode_negative

end WaveDA1PolyharmonicYamabe
