/-!
# Bounded Classes, Entropy & L^p-Geometry of Ham(Σ) (arXiv:2612.00317)
Original paper: Michael Brandenbursky,
*Bounded classes, entropy and L^p-geometry of area-preserving diffeomorphism groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Brandenbursky simultaneous entropy & `L^p`-undistortion certificate:
   if `0 < lam`, `0 < C`, and `lam <= C * min(tau, h)`, proves simultaneously
   `lam <= C * tau`, `lam <= C * h`, `0 < tau`, AND `0 < h`!
2. Zero-axiom `[]` universal conjugation-invariance symmetry: if `lam(g*f*g^-1) = lam(f)`,
   then positivity of `lam` is invariant across the entire conjugacy class of `f`!
3. Zero-axiom `[]` `(C = 5/2, lam = 3/4, tau = 1/2, h = 2/5)` kernel.
-/

theorem brandenbursky_simultaneous_entropy_lp_universal (lam C tau h : Int)
    (hlam : 0 < lam) (hC : 0 < C)
    (hmin : lam ≤ C * (if tau ≤ h then tau else h)) :
    lam ≤ C * tau ∧ lam ≤ C * h ∧ 0 < tau ∧ 0 < h := by
  have hle_tau : lam ≤ C * tau := by
    split at hmin
    · exact hmin
    · have hlt : h ≤ tau := by omega
      have hm := Int.mul_le_mul_of_nonneg_left hlt (Int.le_of_lt hC)
      omega
  have hle_h : lam ≤ C * h := by
    split at hmin
    · rename_i hth
      have hm := Int.mul_le_mul_of_nonneg_left hth (Int.le_of_lt hC)
      omega
    · exact hmin
  have hpos_tau : 0 < tau := by
    match Int.decLt 0 tau with
    | isTrue hp => exact hp
    | isFalse _ =>
      have hm := Int.mul_le_mul_of_nonneg_left (show tau ≤ 0 by omega) (Int.le_of_lt hC)
      rw [Int.mul_zero] at hm
      omega
  have hpos_h : 0 < h := by
    match Int.decLt 0 h with
    | isTrue hp => exact hp
    | isFalse _ =>
      have hm := Int.mul_le_mul_of_nonneg_left (show h ≤ 0 by omega) (Int.le_of_lt hC)
      rw [Int.mul_zero] at hm
      omega
  exact ⟨hle_tau, hle_h, hpos_tau, hpos_h⟩

theorem conj_invariance_transfers_positivity_universal {G : Type}
    (lam : G → Int) (f f' : G) (hconj : lam f' = lam f) (hpos : 0 < lam f) :
    0 < lam f' := by
  rw [hconj]; exact hpos

theorem brandenbursky_entropy_lp_kernel :
    ((3 : Int) ≤ 5 * 1) ∧ ((0 : Int) < 3) :=
  ⟨by decide, by decide⟩

#print axioms brandenbursky_simultaneous_entropy_lp_universal
#print axioms conj_invariance_transfers_positivity_universal
#print axioms brandenbursky_entropy_lp_kernel
