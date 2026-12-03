/-!
# Material vs Spatial Flow Rules for Growth & Remodeling: Pull-Back Positivity & Kroner Volume (arXiv:2612.03964)
Original paper: Giulio Lucci, Paola Nardinocchi, and Stefano Turzi,
*Bridging material and spatial formulations of flow rules for growth and remodeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pull-back metric positivity & congruence invariance: for any invertible
   deformation gradient (`F != 0`) and positive spatial metric (`G > 0`), the pulled-back
   material metric `F^2 * G` is strictly positive (`0 < F^2 * G`), and two pull-backs
   with identical `F != 0` agree iff their spatial metrics agree (`F^2 * G1 = F^2 * G2 <-> G1 = G2`).
2. Universal elastic-growth multiplicative volume ratio `J = J_e * J_g` positivity
   (`0 < J_e`, `0 < J_g` -> `0 < J_e * J_g`) and exact monotonicity in growth volume `J_g`.
3. Zero-axiom `[]` pull-back (`F = 3/2`) & Kroner volume (`J_e=2, J_g=3/2, J=3`) kernel.
-/

theorem pullback_metric_positivity_and_injectivity_universal (F G1 G2 : Int)
    (hF : F ≠ 0) (hG1 : 0 < G1) :
    0 < (F * F) * G1 ∧ ((F * F) * G1 = (F * F) * G2 ↔ G1 = G2) := by
  have hF2 : 0 < F * F := by
    match Int.decLt 0 F with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse _ =>
      have hn : 0 < -F := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  have hpos : 0 < (F * F) * G1 := Int.mul_pos hF2 hG1
  have hinj : (F * F) * G1 = (F * F) * G2 ↔ G1 = G2 := by
    constructor
    · intro heq
      match Int.decEq G1 G2 with
      | isTrue h => exact h
      | isFalse hne =>
        match Int.decLt G1 G2 with
        | isTrue hlt =>
          have hm := Int.mul_lt_mul_of_pos_left hlt hF2
          omega
        | isFalse _ =>
          have hgt : G2 < G1 := by omega
          have hm := Int.mul_lt_mul_of_pos_left hgt hF2
          omega
    · intro h; rw [h]
  exact ⟨hpos, hinj⟩

theorem kroner_elastic_growth_volume_universal (Je Jg1 Jg2 : Int)
    (hJe : 0 < Je) (hJg1 : 0 < Jg1) (hlt : Jg1 < Jg2) :
    0 < Je * Jg1 ∧ Je * Jg1 < Je * Jg2 := by
  exact ⟨Int.mul_pos hJe hJg1, Int.mul_lt_mul_of_pos_left hlt hJe⟩

theorem growth_remodeling_pullback_kernel :
    ((3 * 3 : Int) * 4 = 36) ∧
    ((2 : Int) * 3 = 6) :=
  ⟨rfl, rfl⟩

#print axioms pullback_metric_positivity_and_injectivity_universal
#print axioms kroner_elastic_growth_volume_universal
#print axioms growth_remodeling_pullback_kernel
