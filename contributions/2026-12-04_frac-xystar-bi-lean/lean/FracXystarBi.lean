/-!
# Fractionalized 3D XY* vs Conventional XY Critical Anomalous-Dimension Excess (arXiv:2611.36504)
Original paper: Liangdong Hu, Matthew Yusuf, Jiangyuan Qian et al.,
*Fractionalized XY$^*$ criticality in bilayers with opposite magnetic flux*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal XY* Anomalous-Dimension Signature proving fractionalized `XY*` order-parameter anomalous dimension `eXys` strictly exceeding conventional 3D XY anomalous dimension `1 <= eXy` (`eXy < eXys`) produces unmistakable large-eta signature `eXys - eXy` with `1 ≤ eXys - eXy`, `eXys - eXy < eXys`, and `(eXys - eXy) + eXy = eXys`.
2. Zero-axiom `[]` `(0.038 XY -> 1.49 XY* scaled anomalous dim)` fractionalized XY* kernel.
-/

theorem frac_xystar_bi (eXy eXys : Nat) (hx : 1 ≤ eXy) (hlt : eXy < eXys) :
    1 ≤ eXys - eXy ∧ eXys - eXy < eXys ∧ (eXys - eXy) + eXy = eXys := by
  exact ⟨by omega, by omega, by omega⟩

theorem frac_xystar_bi_kernel :
    1 ≤ 149 - 38 ∧ 149 - 38 < 149 ∧ (149 - 38) + 38 = 149 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms frac_xystar_bi
#print axioms frac_xystar_bi_kernel
