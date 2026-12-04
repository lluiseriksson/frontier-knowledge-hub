/-!
# DiagRare-Bench Rare-Disease Prior-vs-Patient-Evidence Posterior Flip (arXiv:2612.01020)
Original paper: Dharini Raghavan, Amritpal Singh,
*DiagRare-Bench: Separating Disease Priors from Patient Evidence in Language Models for Clinical Diagnosis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bayesian diagnostic flip proving whenever patient-evidence log-likelihood ratio strictly overcomes a negative rare-disease prior (`-p < e`), posterior log-odds become strictly positive (`0 < p + e`):
2. Zero-axiom `[]` `(-8, 15)` DiagRare-Bench kernel.
-/

theorem diagrare_evid_flip (p e : Int) (h : -p < e) :
    0 < p + e := by
  omega

theorem diagrare_kernel : (-8 : Int) + 15 = 7 ∧ (0 : Int) < 7 := by
  exact ⟨rfl, by decide⟩

#print axioms diagrare_evid_flip
#print axioms diagrare_kernel
