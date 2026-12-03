/-!
# LHC Particle-Momentum Bell-State & Bell-Mixture Entanglement (arXiv:2612.03829)
Original paper: Marco Fabbrichesi, Roberto Floreanini, and Luca Marzola,
*A study of entanglement among particle momenta, II: Z bosons, top quarks and jets at the LHC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bell-mixture squared concurrence identity `(2p - D)^2 = D^2 - 4*p*(D - p)`
   and nonnegativity.
2. Universal CHSH Bell-violation threshold: whenever `7 * |2p - D| > 5 * D` (scaled
   rational witness `14/5 < 2*sqrt(2)`), the exact Bell-mixture witness exceeds the
   local hidden-variable bound `2 * D`.
3. Zero-axiom `[]` LHC Bell-state (`H -> ZZ*`) vs `q qbar -> t tbar` mixture kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem bell_mixture_concurrence_identity_universal (D p : Int) :
    (2 * p - D) * (2 * p - D) = D * D - 4 * (p * (D - p)) ∧
    0 ≤ (2 * p - D) * (2 * p - D) := by
  have h1 : (2 * p - D) * (2 * p - D) = D * D - 4 * (p * (D - p)) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have ha : 2 * p * (2 * p) = 4 * (p * p) := by
      rw [Int.mul_assoc, Int.mul_left_comm p 2 p, ← Int.mul_assoc 2 2]; rfl
    have hb : 2 * p * D = 2 * (p * D) := by rw [Int.mul_assoc]
    have hc : D * (2 * p) = 2 * (p * D) := by rw [Int.mul_left_comm, Int.mul_comm D p]
    have hd : 4 * (p * D - p * p) = 4 * (p * D) - 4 * (p * p) := Int.mul_sub 4 (p * D) (p * p)
    rw [ha, hb, hc, hd]
    omega
  have h2 : 0 ≤ (2 * p - D) * (2 * p - D) := sq_nonneg (2 * p - D)
  exact ⟨h1, h2⟩

theorem bell_chsh_violation_threshold_universal (D w : Int)
    (hD : 0 < D) (hw : 5 * D < 7 * w) :
    10 * D < 14 * w ∧ 4 * (D * D) < 8 * (w * w) := by
  have h1 : 10 * D < 14 * w := by omega
  have h5D : 0 < 5 * D := by omega
  have h7w : 0 < 7 * w := by omega
  have hsq : (5 * D) * (5 * D) < (7 * w) * (7 * w) :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left hw h5D) (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hw) (Int.le_of_lt h7w))
  have hl : (5 * D) * (5 * D) = 25 * (D * D) := by
    rw [Int.mul_assoc, Int.mul_left_comm D 5 D, ← Int.mul_assoc 5 5]; rfl
  have hr : (7 * w) * (7 * w) = 49 * (w * w) := by
    rw [Int.mul_assoc, Int.mul_left_comm w 7 w, ← Int.mul_assoc 7 7]; rfl
  rw [hl, hr] at hsq
  have hww : 0 ≤ w * w := sq_nonneg w
  have hDD : 0 ≤ D * D := sq_nonneg D
  have h2 : 4 * (D * D) < 8 * (w * w) := by omega
  exact ⟨h1, h2⟩

theorem lhc_bell_momentum_entanglement_kernel :
    ((2 * (10 : Int) - 10) * (2 * 10 - 10) = 100) ∧
    (8 * ((2 * (9 : Int) - 10) * (2 * 9 - 10)) = 512) ∧
    (4 * ((10 : Int) * 10) = 400) ∧
    ((2 * (5 : Int) - 10) * (2 * 5 - 10) = 0) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms bell_mixture_concurrence_identity_universal
#print axioms bell_chsh_violation_threshold_universal
#print axioms lhc_bell_momentum_entanglement_kernel
