/-!
# OpenNeuroPD Conformal Abstention Selective Risk Reduction (arXiv:2612.00401)
Original paper: Yassine Himeur, Khadija Slimani, Mohammad Abbadi, Shadi Atalla,
*OpenNeuroPD: Uncertainty-Aware Differential Diagnosis of Parkinson's Disease from Blood Transcriptomes with Disentangled Representations and Conformal Abstention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal selective-risk reduction theorem proving abstaining on high-error mimic cohorts (`ePred * nAbs < eAbs * nPred`) strictly lowers selective diagnostic error rate below full-cohort error rate:
2. Zero-axiom `[]` clinical PD/mimic abstention kernel.
-/

theorem conformal_abstention_lowers_risk (ePred nPred eAbs nAbs : Nat)
    (hmimic : ePred * nAbs < eAbs * nPred) :
    ePred * (nPred + nAbs) < (ePred + eAbs) * nPred := by
  rw [Nat.mul_add, Nat.add_mul]
  omega

theorem openneuropd_kernel : 4 * (80 + 20) < (4 + 11) * 80 := by
  decide

#print axioms conformal_abstention_lowers_risk
#print axioms openneuropd_kernel
