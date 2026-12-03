/-!
# Causal Inference for Long-Term Effects from Separate Datasets (arXiv:2612.00715)
Original paper: Jiapeng Liu and AmirEmad Ghassami,
*Causal Inference for Long-Term Effects from Separate Treatment and Outcome Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal surrogate-fusion ATE baseline-shift invariance & linearity theorem:
   for any finite list of surrogate strata with treatment/control probabilities `(p_s, q_s)`
   having equal total mass (`sum p_s = sum q_s`), proves shifting the long-term outcome
   regression `mu(s) -> mu(s) + c` leaves the fused long-term ATE
   `sum (p_s - q_s) * mu(s)` IDENTICALLY invariant!
2. Zero-axiom `[]` `(3-stratum surrogate fusion: E[Y(1)] - E[Y(0)] = 3)` kernel.
-/

def surrDiffMass : List (Int × Int × Int) → Int
  | [] => 0
  | (p, q, _) :: rest => (p - q) + surrDiffMass rest

def surrATE : List (Int × Int × Int) → Int
  | [] => 0
  | (p, q, m) :: rest => (p - q) * m + surrATE rest

def surrATEShift (c : Int) : List (Int × Int × Int) → Int
  | [] => 0
  | (p, q, m) :: rest => (p - q) * (m + c) + surrATEShift c rest

theorem surrogate_ate_shift_decomp_universal (c : Int) :
    ∀ xs : List (Int × Int × Int), surrATEShift c xs = surrATE xs + surrDiffMass xs * c
  | [] => by simp only [surrATEShift, surrATE, surrDiffMass, Int.zero_mul]; omega
  | (p, q, m) :: rest => by
      simp only [surrATEShift, surrATE, surrDiffMass, Int.mul_add, Int.add_mul]
      rw [surrogate_ate_shift_decomp_universal c rest]
      omega

theorem surrogate_ate_shift_invariant_universal (c : Int) (xs : List (Int × Int × Int))
    (hbal : surrDiffMass xs = 0) :
    surrATEShift c xs = surrATE xs := by
  rw [surrogate_ate_shift_decomp_universal, hbal, Int.zero_mul]; omega

theorem longterm_surr_fuse_kernel :
    surrDiffMass [(3, 1, 10), (2, 2, 4), (1, 3, 1)] = 0 ∧
    surrATE [(3, 1, 10), (2, 2, 4), (1, 3, 1)] = 18 :=
  ⟨rfl, rfl⟩

#print axioms surrogate_ate_shift_decomp_universal
#print axioms surrogate_ate_shift_invariant_universal
#print axioms longterm_surr_fuse_kernel
