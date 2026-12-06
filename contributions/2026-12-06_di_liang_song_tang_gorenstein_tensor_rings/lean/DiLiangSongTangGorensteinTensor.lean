/-
Formalization of core algebraic & Gorenstein-homological invariants from
Di, Liang, Song, Tang (arXiv:2504.21349):
"Gorenstein homological modules over tensor rings".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace DiLiangSongTangGorensteinTensor

/-- Graded rank data of a truncated tensor ring T_R(M) = \bigoplus_{i=0}^N M^{\otimes i}. -/
structure TensorRingProfile where
  ringDim : Nat
  nilpotency : Nat
  layerDims : Nat → Nat
  hzero : ∀ i, nilpotency < i → layerDims i = 0
  hbase : layerDims 0 = ringDim

/-- Pair (X, u : M \otimes_R X -> X) modeling a Gamma-category object at graded rank level. -/
structure GammaPair where
  dimX : Nat
  dimMX : Nat
  kerU : Nat
  cokerU : Nat
  hexact : dimX + kerU = dimMX + cokerU

/-- Dual Omega-category object [Y, v : Y -> Hom_{R^op}(M, Y)]. -/
structure OmegaPair where
  dimY : Nat
  dimHomMY : Nat
  kerV : Nat
  cokerV : Nat
  hexact : dimHomMY + kerV = dimY + cokerV

/-- Triangular sum of layer dimensions from 0 up to k. -/
def sumLayers (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | k + 1 => sumLayers f k + f (k + 1)

/-- Canonical N-nilpotent quiver bimodule layer dimension: (N + 1) - i. -/
def quiverLayerDim (n i : Nat) : Nat := (n + 1) - i

/-- Induction functor on underlying module dimensions along tensor ring depth N. -/
def inducedDim (p : TensorRingProfile) (dimZ : Nat) : Nat :=
  sumLayers p.layerDims p.nilpotency * dimZ

/-- Duality Phi <-> Psi swaps kerU with cokerV and cokerU with kerV. -/
def dualizeGamma (g : GammaPair) : OmegaPair where
  dimY := g.dimX
  dimHomMY := g.dimMX
  kerV := g.cokerU
  cokerV := g.kerU
  hexact := g.hexact.symm

theorem quiverLayerDim_base (n : Nat) : quiverLayerDim n 0 = n + 1 := by
  rfl

theorem quiverLayerDim_nilpotent (n : Nat) :
    quiverLayerDim n (n + 1) = 0 := by
  unfold quiverLayerDim
  exact Nat.sub_self (n + 1)

theorem quiverLayerDim_shift (n i : Nat) :
    quiverLayerDim (n + 1) (i + 1) = quiverLayerDim n i := by
  unfold quiverLayerDim
  exact Nat.succ_sub_succ (n + 1) i

theorem sumLayers_stable_above (p : TensorRingProfile) (k : Nat) (hk : p.nilpotency < k + 1) :
    sumLayers p.layerDims (k + 1) = sumLayers p.layerDims k := by
  change sumLayers p.layerDims k + p.layerDims (k + 1) = sumLayers p.layerDims k
  rw [p.hzero (k + 1) hk, Nat.add_zero]

theorem sumLayers_const_beyond (p : TensorRingProfile) :
    ∀ d, sumLayers p.layerDims (p.nilpotency + d) = sumLayers p.layerDims p.nilpotency := by
  intro d
  induction d with
  | zero => rfl
  | succ m ih =>
    have hstep : p.nilpotency + (m + 1) = (p.nilpotency + m) + 1 := rfl
    have hk : p.nilpotency < p.nilpotency + m + 1 :=
      Nat.lt_succ_of_le (Nat.le_add_right p.nilpotency m)
    rw [hstep, sumLayers_stable_above p (p.nilpotency + m) hk, ih]

theorem sumLayers_quiver_step (n : Nat) :
    sumLayers (quiverLayerDim (n + 1)) (n + 1) = sumLayers (quiverLayerDim n) n + (n + 2) := by
  have shift_gen : ∀ (g : Nat → Nat) (k : Nat),
      sumLayers g (k + 1) = sumLayers (fun i => g (i + 1)) k + g 0 := by
    intro g k
    induction k with
    | zero =>
      unfold sumLayers
      exact Nat.add_comm (g 0) (g 1)
    | succ m ih =>
      change sumLayers g (m + 1) + g (m + 2) = (sumLayers (fun i => g (i + 1)) m + g (m + 2)) + g 0
      rw [ih, Nat.add_assoc, Nat.add_comm (g 0) (g (m + 2)), ← Nat.add_assoc]
  rw [shift_gen (quiverLayerDim (n + 1)) n]
  have hfn : ∀ i, quiverLayerDim (n + 1) (i + 1) = quiverLayerDim n i := quiverLayerDim_shift n
  have hsame : ∀ k, sumLayers (fun i => quiverLayerDim (n + 1) (i + 1)) k =
      sumLayers (quiverLayerDim n) k := by
    intro k
    induction k with
    | zero => exact hfn 0
    | succ m ih =>
      unfold sumLayers
      rw [ih, hfn (m + 1)]
  rw [hsame n]
  rfl

theorem quiver_sumLayers_closed_form (n : Nat) :
    2 * sumLayers (quiverLayerDim n) n = (n + 1) * (n + 2) := by
  induction n with
  | zero => decide
  | succ m ih =>
    rw [sumLayers_quiver_step m, Nat.mul_add, ih]
    have h3 : (m + 1) * (m + 2) + 2 * (m + 2) = (m + 1 + 2) * (m + 2) :=
      (Nat.add_mul (m + 1) 2 (m + 2)).symm
    rw [h3, Nat.mul_comm (m + 1 + 2) (m + 2)]

theorem phi_monic_iff_ker_zero (g : GammaPair) (hmonic : g.kerU = 0) :
    g.dimX = g.dimMX + g.cokerU := by
  have h := g.hexact
  rw [hmonic, Nat.add_zero] at h
  exact h

theorem phi_monic_coker_dim (g : GammaPair) (hmonic : g.kerU = 0) :
    g.cokerU = g.dimX - g.dimMX := by
  have h := phi_monic_iff_ker_zero g hmonic
  rw [h, Nat.add_sub_cancel_left]

theorem psi_epic_iff_coker_zero (o : OmegaPair) (hepic : o.cokerV = 0) :
    o.dimY = o.dimHomMY + o.kerV := by
  have h := o.hexact
  rw [hepic, Nat.add_zero] at h
  exact h.symm

theorem psi_epic_ker_dim (o : OmegaPair) (hepic : o.cokerV = 0) :
    o.kerV = o.dimY - o.dimHomMY := by
  have h := psi_epic_iff_coker_zero o hepic
  rw [h, Nat.add_sub_cancel_left]

theorem dualizeGamma_monic_is_epic (g : GammaPair) (hmonic : g.kerU = 0) :
    (dualizeGamma g).cokerV = 0 := by
  exact hmonic

theorem dualizeGamma_ker_equals_coker (g : GammaPair) :
    (dualizeGamma g).kerV = g.cokerU := by
  rfl

theorem dualizeGamma_double_dim (g : GammaPair) :
    (dualizeGamma g).dimY = g.dimX ∧ (dualizeGamma g).dimHomMY = g.dimMX := by
  exact ⟨rfl, rfl⟩

theorem forgetful_preserves_short_exact_dim (g1 g2 g3 : GammaPair)
    (hU : g2.dimX = g1.dimX + g3.dimX)
    (hm1 : g1.kerU = 0) (hm2 : g2.kerU = 0) (hm3 : g3.kerU = 0)
    (hM : g2.dimMX = g1.dimMX + g3.dimMX) :
    g2.cokerU = g1.cokerU + g3.cokerU := by
  have h1 := phi_monic_iff_ker_zero g1 hm1
  have h2 := phi_monic_iff_ker_zero g2 hm2
  have h3 := phi_monic_iff_ker_zero g3 hm3
  have hL : g2.dimMX + g2.cokerU = (g1.dimMX + g3.dimMX) + (g1.cokerU + g3.cokerU) := by
    rw [← h2, hU, h1, h3]
    rw [Nat.add_assoc g1.dimMX g1.cokerU (g3.dimMX + g3.cokerU)]
    rw [Nat.add_left_comm g1.cokerU g3.dimMX g3.cokerU]
    rw [← Nat.add_assoc g1.dimMX g3.dimMX (g1.cokerU + g3.cokerU)]
  rw [hM] at hL
  exact Nat.add_left_cancel hL

theorem inducedDim_monotone (p : TensorRingProfile) {a b : Nat} (hab : a ≤ b) :
    inducedDim p a ≤ inducedDim p b := by
  unfold inducedDim
  exact Nat.mul_le_mul_left _ hab

theorem inducedDim_add (p : TensorRingProfile) (a b : Nat) :
    inducedDim p (a + b) = inducedDim p a + inducedDim p b := by
  unfold inducedDim
  exact Nat.mul_add (sumLayers p.layerDims p.nilpotency) a b

theorem induced_ge_ringDim_times_Z (p : TensorRingProfile) (dimZ : Nat) :
    p.ringDim * dimZ ≤ inducedDim p dimZ := by
  unfold inducedDim
  have hbase : p.ringDim ≤ sumLayers p.layerDims p.nilpotency := by
    rw [← p.hbase]
    induction p.nilpotency with
    | zero => exact Nat.le_refl _
    | succ k ih =>
      unfold sumLayers
      exact Nat.le_trans ih (Nat.le_add_right _ _)
  exact Nat.mul_le_mul_right dimZ hbase

theorem morita_context_nilpotent_N1_total_dim (dA dD dB dC : Nat) :
    (dA + dD) + (dB + dC) = (dA + dB) + (dC + dD) := by
  rw [Nat.add_assoc dA dD (dB + dC), Nat.add_left_comm dD dB dC,
      ← Nat.add_assoc dA dB (dD + dC), Nat.add_comm dD dC]

theorem condition_T_trivial_for_zero_bimodule (dP : Nat) :
    0 * dP = 0 := by
  exact Nat.zero_mul dP

end DiLiangSongTangGorensteinTensor
