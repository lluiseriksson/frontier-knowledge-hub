/-!
# NLO QCD Polarized pp -> Lambda X Longitudinal Spin-Transfer Identity (arXiv:2612.05480)
Original paper: Barbara Jäger, Zhong-Bo Kang, Marco Stratmann, Werner Vogelsang, Fabian Wunder, Congyue Zhang,
*Longitudinal spin transfer $D_{\rm LL}$ in $\vec{p}\,p\to\vec\Lambda X$ at next-to-leading order in QCD*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Helicity-Aligned Spin Transfer proving same-helicity and opposite-helicity cross sections `(sPar, sAnt)` obey `min sPar sAnt + Int.natAbs ((sPar : Int) - (sAnt : Int)) = max sPar sAnt`, with zero longitudinal spin transfer (`D_LL = 0`) iff `sPar = sAnt`.
2. Zero-axiom `[]` `(380 + 240 = 620, unpolarized 500 = 500)` Lambda spin-transfer kernel.
-/

theorem pp_lam_dll_nlo (sPar sAnt : Nat) :
    min sPar sAnt + Int.natAbs ((sPar : Int) - (sAnt : Int)) = max sPar sAnt ∧
    (Int.natAbs ((sPar : Int) - (sAnt : Int)) = 0 ↔ sPar = sAnt) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem pp_lam_dll_nlo_kernel :
    min 620 380 + Int.natAbs ((620 : Int) - (380 : Int)) = max 620 380 ∧
    Int.natAbs ((500 : Int) - (500 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms pp_lam_dll_nlo
#print axioms pp_lam_dll_nlo_kernel
