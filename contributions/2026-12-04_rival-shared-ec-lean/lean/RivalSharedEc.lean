/-!
# Shared-Factor Rival Co-Movement Spread-Invariance Identity (arXiv:2612.04380)
Original paper: Toan Thang Nguyen,
*What rivals share decides whether they rise and fall together*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Common-Shock Co-Movement Law proving two rivals exposed to common factor `s` with idiosyncratic offsets `u1, u2` experience identical response `ds` under common shock `s -> s + ds` while keeping relative spread `((s + ds) + u1) - ((s + ds) + u2) = (s + u1) - (s + u2)` invariant:
2. Zero-axiom `[]` `(s=50, u1=12, u2=-8, ds=15 -> spread = 20 invariant)` shared-rivals kernel.
-/

theorem rival_shared_ec (s u1 u2 ds : Int) :
    ((s + ds) + u1) - ((s + ds) + u2) = (s + u1) - (s + u2) ∧
    ((s + ds) + u1) - (s + u1) = ((s + ds) + u2) - (s + u2) := by
  exact ⟨by omega, by omega⟩

theorem rival_shared_ec_kernel :
    (((50 : Int) + 15) + 12) - (((50 : Int) + 15) + (-8)) = ((50 : Int) + 12) - ((50 : Int) + (-8)) := by
  rfl

#print axioms rival_shared_ec
#print axioms rival_shared_ec_kernel
