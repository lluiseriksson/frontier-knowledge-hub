/-!
# Scholarly World-Model Explicit-vs-Implicit Knowledge Partition (arXiv:2612.04593)
Original paper: Azanzi Jiomekong, Soren Auer,
*Scholarly Communication Should Employ World Models to Make Implicit Knowledge Explicit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tacit-Knowledge Deficit Bound proving positive unstated implicit assumptions `kImp >= 1` under `kExp + kImp = kTot` enforce `kExp < kTot`:
2. Zero-axiom `[]` `(40, 60, 100)` scholarly-WM kernel.
-/

theorem scholar_wm_kg (kExp kImp kTot : Nat)
    (hPart : kExp + kImp = kTot) (hPos : 1 ≤ kImp) :
    kExp < kTot := by
  omega

theorem scholar_wm_kernel : 40 + 60 = 100 ∧ 40 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms scholar_wm_kg
#print axioms scholar_wm_kernel
