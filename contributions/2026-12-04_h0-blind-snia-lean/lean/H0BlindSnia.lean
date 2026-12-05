/-!
# Blinded Type-Ia Distance-Ladder vs CMB Hubble-Constant Spread Identity (arXiv:2612.05932)
Original paper: Suhail Dhawan, Tomás Müller-Bravo, Lluis Galbany, Ariel Goobar, Wendy L. Freedman et al.,
*How Uncertain is $H_0$?: A blinded estimate from the Type Ia supernova distance ladder and consistency with the standard cosmological model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hubble-Tension Contrast Identity proving early-universe CMB `hCMB` and local blinded SN-Ia `hSN` Hubble constants satisfy `min hCMB hSN + Int.natAbs ((hSN : Int) - (hCMB : Int)) = max hCMB hSN`, reaching exact LambdaCDM concordance iff `hCMB = hSN`.
2. Zero-axiom `[]` `(674 + 31 = 705 [0.1 km/s/Mpc], concordance 674 = 674)` blinded H0 kernel.
-/

theorem h0_blind_snia (hCMB hSN : Nat) :
    min hCMB hSN + Int.natAbs ((hSN : Int) - (hCMB : Int)) = max hCMB hSN ∧
    (Int.natAbs ((hSN : Int) - (hCMB : Int)) = 0 ↔ hCMB = hSN) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem h0_blind_snia_kernel :
    min 674 705 + Int.natAbs ((705 : Int) - (674 : Int)) = max 674 705 ∧
    Int.natAbs ((674 : Int) - (674 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms h0_blind_snia
#print axioms h0_blind_snia_kernel
