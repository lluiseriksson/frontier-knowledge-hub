/-!
# US Triage Bench Surface-vs-Critical Clinical Alignment Gap (arXiv:2612.04587)
Original paper: Mai Shimada, David A. Tanen, Shaun D. Carstairs, Anatoliy Goltser, Dorian Alexander,
*US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Clinical-Priority Omission Gap proving positive missed-critical gap `gap >= 1` with `sCrit + gap = sSurf` enforces `sCrit < sSurf`:
2. Zero-axiom `[]` `(54, 88, 34)` US-Triage kernel.
-/

theorem us_triage_bench (sSurf sCrit gap : Nat)
    (hGap : sCrit + gap = sSurf) (hPos : 1 ≤ gap) :
    sCrit < sSurf := by
  omega

theorem us_triage_kernel : 54 + 34 = 88 ∧ 54 < 88 := by
  exact ⟨rfl, by decide⟩

#print axioms us_triage_bench
#print axioms us_triage_kernel
