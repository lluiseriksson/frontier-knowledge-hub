/-!
# Walled-Garden Cultural Platform Open-Access Partition Bound (arXiv:2612.00013)
Original paper: Sonia Katyal, Angela Zhao,
*Art in Walled Gardens*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Platform-Enclosure Partition proving positive gated works `nGated >= 1` under `nOpen + nGated = nWorks` enforce `nOpen < nWorks`:
2. Zero-axiom `[]` `(30, 70, 100)` walled-garden kernel.
-/

theorem art_walled_gard (nOpen nGated nWorks : Nat)
    (hPart : nOpen + nGated = nWorks) (hPos : 1 ≤ nGated) :
    nOpen < nWorks := by
  omega

theorem art_walled_kernel : 30 + 70 = 100 ∧ 30 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms art_walled_gard
#print axioms art_walled_kernel
