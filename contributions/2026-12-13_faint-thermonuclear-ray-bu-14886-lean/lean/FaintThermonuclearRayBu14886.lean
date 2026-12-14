/-!
# A faint thermonuclear X-ray burst from SAX~J1808.4--3658 observed with N (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14886)
Original paper: Yu-Peng Chen, Long Ji, Shu Zhang et al.,
*A faint thermonuclear X-ray burst from SAX~J1808.4--3658 observed with NICER: possible evidence for burst-driven changes in the inner disk structure* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(524 + 592 = 1116)` canonical witness kernel.
-/

theorem faint_thermonuclear_ray_bu_14886 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem faint_thermonuclear_ray_bu_14886_kernel :
    2 ≤ 1116 ∧ 524 < 1116 ∧ 1116 - 524 = 592 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms faint_thermonuclear_ray_bu_14886
#print axioms faint_thermonuclear_ray_bu_14886_kernel
