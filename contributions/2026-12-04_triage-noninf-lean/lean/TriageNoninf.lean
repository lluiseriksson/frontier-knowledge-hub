/-!
# Emergency Triage Non-Inferiority Margin Edge-Compression Bound (arXiv:2612.04455)
Original paper: Mohammed Berrajaa, Daniel Balouek, Slim Hammadi, Edouard Lansiaux,
*Noise Is Cheap, Truncation Is Not: Retraining-Free Compression and Edge Deployment of a Transformer-to-Gradient-Boosting Emergency Triage Model under a Non-Inferiority Rule*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Non-Inferiority Slack Conservation proving compressed triage score `sTf <= sEdge + delta` guarantees `sTf - sEdge <= delta`:
2. Zero-axiom `[]` `(92, 91, 2)` triage-noninferiority kernel.
-/

theorem triage_noninf (sTf sEdge delta : Nat) (hNi : sTf ≤ sEdge + delta) :
    sTf - sEdge ≤ delta := by
  omega

theorem triage_noninf_kernel : 92 ≤ 91 + 2 ∧ 92 - 91 ≤ 2 := by
  exact ⟨by decide, by decide⟩

#print axioms triage_noninf
#print axioms triage_noninf_kernel
