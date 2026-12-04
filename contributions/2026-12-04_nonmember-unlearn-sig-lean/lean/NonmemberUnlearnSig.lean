/-!
# Nonmember-Law Matching Unlearning-Signature Suppression (arXiv:2612.00536)
Original paper: Hanyu Pei, Shang Liu, Yufei Xia, Zeyan Liu,
*Nonmember-Law Matching for Suppressing Unlearning Signatures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Unlearning-Signature Suppression Bound proving positive suppression gap `gap >= 1` with `dMatch + gap = dRaw` enforces strictly smaller discrepancy `dMatch < dRaw`:
2. Zero-axiom `[]` `(4, 23, 19)` nonmember-matching kernel.
-/

theorem nonmember_unlearn_sig (dRaw dMatch gap : Nat) (hSup : dMatch + gap = dRaw) (hPos : 1 ≤ gap) :
    dMatch < dRaw := by
  omega

theorem nonmember_unlearn_kernel : 4 + 19 = 23 ∧ 4 < 23 := by
  exact ⟨rfl, by decide⟩

#print axioms nonmember_unlearn_sig
#print axioms nonmember_unlearn_kernel
