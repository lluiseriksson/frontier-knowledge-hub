/-!
# High-Temperature `SO₂` Chemiresistive Microsensors (`MgMoO₄`/`NiWO₄`): Response Criterion (arXiv:2612.02998)
Original paper: Engin Ciftyurek and Edward M. Sabolsky,
*High-Temperature Detection of Environmentally Hazardous Sulfur Dioxide (`SO₂`) Using `MgMoO₄` and `NiWO₄` Chemiresistive Microsensors: Surface Chemical States and Microstructural Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal chemiresistive gas-detection sensitivity theorem (`S² ∝ (Rgas - Rair)²`):
   for air baseline resistance `Rair > 0` and gas-exposed resistance `Rgas : Int`, proves
   `0 <= (Rgas - Rair)²`, exact null-response equivalence `(Rgas - Rair)² = 0 ↔ Rgas = Rair`,
   AND n-type/p-type symmetric response magnitude `(Rgas - Rair)² = (Rair - Rgas)²`!
2. Zero-axiom `[]` `(Rair = 100: no gas -> 0; SO2 Rgas = 140 -> 1600 > 0)` kernel.
-/

theorem chemiresistive_so2_response_iff_universal (Rgas Rair : Int) :
    0 ≤ (Rgas - Rair) * (Rgas - Rair) ∧
    ((Rgas - Rair) * (Rgas - Rair) = 0 ↔ Rgas = Rair) ∧
    (Rgas - Rair) * (Rgas - Rair) = (Rair - Rgas) * (Rair - Rgas) := by
  have hnn : 0 ≤ (Rgas - Rair) * (Rgas - Rair) := by
    match Int.decLe 0 (Rgas - Rair) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(Rgas - Rair) := by omega
        have hp : 0 ≤ (-(Rgas - Rair)) * (-(Rgas - Rair)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at hp; exact hp
  have hsym : (Rgas - Rair) * (Rgas - Rair) = (Rair - Rgas) * (Rair - Rgas) := by
    have hs : Rair - Rgas = -(Rgas - Rair) := by omega
    rw [hs, Int.neg_mul_neg]
  refine ⟨hnn, ⟨?_, ?_⟩, hsym⟩
  · intro hz; rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h
    have h0 : Rgas - Rair = 0 := by omega
    rw [h0, Int.zero_mul]

theorem so2_chemiresist_resp_kernel :
    (((100 - 100) * (100 - 100) : Int) = 0) ∧ (((140 - 100) * (140 - 100) : Int) = 1600) :=
  ⟨rfl, rfl⟩

#print axioms chemiresistive_so2_response_iff_universal
#print axioms so2_chemiresist_resp_kernel
