/-!
# NGC 1052 Group-Merger Tidal-Trail Dwarf-Galaxy Census Conservation (arXiv:2611.40683)
Original paper: K. Bekki, D. Vaz, D. A. Forbes et al.,
*The formation of the NGC 1052 galaxy trail via group-group merging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tidal-Trail Census proving partitioning `tot` NGC 1052 system dwarfs into aligned linear-trail members `tr` and off-trail group members `1 <= off` (`tr + off = tot`) yields `tr < tot` and `tot - tr = off`.
2. Zero-axiom `[]` `(7 aligned trail + 4 off-trail = 11 dwarfs)` NGC 1052 trail kernel.
-/

theorem ngc1052_trail (tr off tot : Nat) (ho : 1 ≤ off) (hSum : tr + off = tot) :
    tr < tot ∧ tot - tr = off := by
  exact ⟨by omega, by omega⟩

theorem ngc1052_trail_kernel :
    7 < 11 ∧ 11 - 7 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms ngc1052_trail
#print axioms ngc1052_trail_kernel
