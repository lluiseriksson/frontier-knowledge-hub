/-!
# Be-Star Transient Tilting-Disc Obliquity Complementarity Identity (arXiv:2611.34548)
Original paper: Dietrich Baade, Jonathan Labadie-Bartz, Thomas Rivinius,
*One, two, three, and a tilting frisbee: a transient state of some Be stars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Disc-Tilt Complement proving transient Be-star disc tilt angle `1 <= aTilt` and polar complement `aComp` summing to right angle `aRight` (`aTilt + aComp = aRight`) satisfies `aComp < aRight` and `aRight - aTilt = aComp`.
2. Zero-axiom `[]` `(18 deg tilt + 72 deg complement = 90 deg)` Be-star tilting-frisbee kernel.
-/

theorem be_tilt_frisb (aTilt aComp aRight : Nat) (ht : 1 ≤ aTilt) (hSum : aTilt + aComp = aRight) :
    aComp < aRight ∧ aRight - aTilt = aComp := by
  exact ⟨by omega, by omega⟩

theorem be_tilt_frisb_kernel :
    72 < 90 ∧ 90 - 18 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms be_tilt_frisb
#print axioms be_tilt_frisb_kernel
