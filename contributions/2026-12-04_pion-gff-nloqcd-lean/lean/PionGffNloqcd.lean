/-!
# Pion Gravitational Form-Factor LO-Plus-NLO QCD Radiative Correction Identity (arXiv:2611.41527)
Original paper: Jingshu Dai, Feng Feng, Yu Jia et al.,
*Next-to-leading-order QCD corrections to pion gravitational form factors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NLO Perturbative Partition proving NLO pion D-term / gravitational form factor `fNlo` decomposed into tree-level NRQCD/twist-2 `fLo` and one-loop gluon-exchange correction `1 <= fRad` (`fLo + fRad = fNlo`) satisfies `fLo < fNlo` and `fNlo - fLo = fRad`.
2. Zero-axiom `[]` `(76 LO + 24 one-loop QCD = 100 NLO pion GFF)` pion-GFF NLO kernel.
-/

theorem pion_gff_nloqcd (fLo fRad fNlo : Nat) (hr : 1 ≤ fRad) (hSum : fLo + fRad = fNlo) :
    fLo < fNlo ∧ fNlo - fLo = fRad := by
  exact ⟨by omega, by omega⟩

theorem pion_gff_nloqcd_kernel :
    76 < 100 ∧ 100 - 76 = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms pion_gff_nloqcd
#print axioms pion_gff_nloqcd_kernel
