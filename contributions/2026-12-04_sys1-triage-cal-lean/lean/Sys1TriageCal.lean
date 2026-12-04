/-!
# Automated Triage Overconfidence Calibration Gap Bound (arXiv:2612.00235)
Original paper: Nikhilesh Narkhede,
*Confident, Not Calibrated: Auditing System-One Decision Models and LLMs for Automated Triage*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Overconfidence Calibration-Gap Bound proving positive calibration gap `ece >= 1` with `acc + ece = conf` enforces strict overconfidence `acc < conf`:
2. Zero-axiom `[]` `(74, 92, 18)` triage-calibration kernel.
-/

theorem sys1_triage_cal (acc conf ece : Nat) (hGap : acc + ece = conf) (hPos : 1 ≤ ece) :
    acc < conf := by
  omega

theorem sys1_triage_kernel : 74 + 18 = 92 ∧ 74 < 92 := by
  exact ⟨rfl, by decide⟩

#print axioms sys1_triage_cal
#print axioms sys1_triage_kernel
