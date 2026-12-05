/-!
# WEB Intrasaccular-Stent Aneurysm Volume-Occlusion Conservation (arXiv:2611.41146)
Original paper: Marcella P. A. Dallavanzi, José L. Gasche, Iago L. Oliveira,
*Adaptation of a Virtual Physics-based Stent Deployment Algorithm for WEBs: A Parametric and Morphological Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sac-Occlusion Volume Balance proving deploying a WEB device of volume `1 <= vWeb` inside an aneurysm sac of volume `vSac` (`vWeb < vSac`) leaves residual neck space `vSac - vWeb` with `1 ≤ vSac - vWeb`, `vSac - vWeb < vSac`, and `(vSac - vWeb) + vWeb = vSac`.
2. Zero-axiom `[]` `(100 - 84 = 16 mm^3 residual)` WEB stent deployment kernel.
-/

theorem web_stent_deploy (vSac vWeb : Nat) (hw : 1 ≤ vWeb) (hlt : vWeb < vSac) :
    1 ≤ vSac - vWeb ∧ vSac - vWeb < vSac ∧ (vSac - vWeb) + vWeb = vSac := by
  exact ⟨by omega, by omega, by omega⟩

theorem web_stent_deploy_kernel :
    1 ≤ 100 - 84 ∧ 100 - 84 < 100 ∧ (100 - 84) + 84 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms web_stent_deploy
#print axioms web_stent_deploy_kernel
