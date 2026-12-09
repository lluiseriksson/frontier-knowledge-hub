/-
  arXiv:2612.10792 — Phased Array Beamsteering Gain & Cascade EVM Quadrature Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PhasedArrayBeamEvm

def evmSq2 (e1 e2 : Int) : Int := e1 * e1 + e2 * e2

def evmSq3 (e1 e2 e3 : Int) : Int := e1 * e1 + e2 * e2 + e3 * e3

def beamGainSum (pE gLog10 gTx : Int) : Int := pE + gLog10 + gTx

def activeReflCap (s1 s2 s3 s4 : Int) : Int := s1 + s2 + s3 + s4

theorem pa_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem evmSq2_nonneg (e1 e2 : Int) : 0 <= evmSq2 e1 e2 :=
  Int.add_nonneg (pa_sq_nonneg e1) (pa_sq_nonneg e2)

theorem evmSq2_zero : evmSq2 0 0 = 0 := rfl

theorem evmSq2_comm (e1 e2 : Int) : evmSq2 e1 e2 = evmSq2 e2 e1 :=
  Int.add_comm (e1 * e1) (e2 * e2)

theorem evmSq2_ge_first (e1 e2 : Int) : e1 * e1 <= evmSq2 e1 e2 := by
  unfold evmSq2
  have h := Int.add_le_add_left (pa_sq_nonneg e2) (e1 * e1)
  rw [Int.add_zero] at h
  exact h

theorem evmSq2_scale (k e1 e2 : Int) : evmSq2 (k * e1) (k * e2) = k * k * evmSq2 e1 e2 := by
  unfold evmSq2
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf e1, hf e2, <- Int.mul_add (k * k) (e1 * e1) (e2 * e2)]

theorem evmSq3_nonneg (e1 e2 e3 : Int) : 0 <= evmSq3 e1 e2 e3 :=
  Int.add_nonneg (evmSq2_nonneg e1 e2) (pa_sq_nonneg e3)

theorem evmSq3_ge_evmSq2 (e1 e2 e3 : Int) : evmSq2 e1 e2 <= evmSq3 e1 e2 e3 := by
  unfold evmSq3 evmSq2
  have h := Int.add_le_add_left (pa_sq_nonneg e3) (e1 * e1 + e2 * e2)
  rw [Int.add_zero] at h
  exact h

theorem evmSq3_ge_third (e1 e2 e3 : Int) : e3 * e3 <= evmSq3 e1 e2 e3 := by
  unfold evmSq3
  have h := Int.add_le_add_right (evmSq2_nonneg e1 e2) (e3 * e3)
  rw [Int.zero_add] at h
  exact h

theorem evmSq3_even (e1 e2 e3 : Int) : evmSq3 (-e1) (-e2) (-e3) = evmSq3 e1 e2 e3 := by
  unfold evmSq3
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem evmSq3_scale (k e1 e2 e3 : Int) :
    evmSq3 (k * e1) (k * e2) (k * e3) = k * k * evmSq3 e1 e2 e3 := by
  unfold evmSq3
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf e1, hf e2, hf e3, <- Int.mul_add (k * k) (e1 * e1) (e2 * e2), <- Int.mul_add (k * k) (e1 * e1 + e2 * e2) (e3 * e3)]

theorem beamGainSum_mono_array {pE g1 g2 gTx : Int} (hg : g1 <= g2) :
    beamGainSum pE g1 gTx <= beamGainSum pE g2 gTx :=
  Int.add_le_add_right (Int.add_le_add_left hg pE) gTx

theorem beamGainSum_mono_tx {pE gL t1 t2 : Int} (ht : t1 <= t2) :
    beamGainSum pE gL t1 <= beamGainSum pE gL t2 := Int.add_le_add_left ht (pE + gL)

theorem beamGainSum_zero_array (pE gTx : Int) : beamGainSum pE 0 gTx = pE + gTx := by
  unfold beamGainSum
  rw [Int.add_zero]

theorem beamGainSum_ge_pe {pE gL gTx : Int} (h1 : 0 <= gL) (h2 : 0 <= gTx) :
    pE <= beamGainSum pE gL gTx := by
  unfold beamGainSum
  have h := Int.add_le_add_left (Int.add_nonneg h1 h2) pE
  rw [Int.add_zero] at h
  rw [Int.add_assoc pE gL gTx]
  exact h

theorem activeReflCap_nonneg {s1 s2 s3 s4 : Int}
    (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) (h4 : 0 <= s4) :
    0 <= activeReflCap s1 s2 s3 s4 :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4

theorem activeReflCap_mono {a1 a2 b1 b2 c1 c2 d1 d2 : Int}
    (ha : a1 <= a2) (hb : b1 <= b2) (hc : c1 <= c2) (hd : d1 <= d2) :
    activeReflCap a1 b1 c1 d1 <= activeReflCap a2 b2 c2 d2 :=
  Int.add_le_add (Int.add_le_add (Int.add_le_add ha hb) hc) hd

theorem activeReflCap_zero : activeReflCap 0 0 0 0 = 0 := rfl

theorem activeReflCap_scale (k s1 s2 s3 s4 : Int) :
    activeReflCap (k * s1) (k * s2) (k * s3) (k * s4) = k * activeReflCap s1 s2 s3 s4 := by
  unfold activeReflCap
  rw [<- Int.mul_add k s1 s2, <- Int.mul_add k (s1 + s2) s3, <- Int.mul_add k (s1 + s2 + s3) s4]

theorem activeReflCap_diag_dom {s1 s2 s3 s4 cap : Int} (h : activeReflCap s1 s2 s3 s4 < cap) :
    0 < cap - activeReflCap s1 s2 s3 s4 := Int.sub_pos.mpr h

end PhasedArrayBeamEvm
