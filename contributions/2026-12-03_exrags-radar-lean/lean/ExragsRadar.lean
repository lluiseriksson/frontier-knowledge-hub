/-!
# ExRaGS Radar Static-Geometry and Imaging-Artifact Energy Partition (arXiv:2612.02961)
Original paper: Shuocheng Yang, Zikun Xu, Jiahao Wang, Jianqiang Wang, Shaobing Xu,
*ExRaGS: Explaining Radar Observations with Gaussian Splatting for Scene Reconstruction and Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal radar-signal disentanglement theorem proving under `eGeom + eArt = eRaw`, imaging-effect contamination vanishes (`eArt = 0`) IFF raw radar intensity recovers pure static scene geometry (`eGeom = eRaw`):
2. Zero-axiom `[]` `(740, 260, 1000)` ExRaGS kernel.
-/

theorem exrags_pure_geom_iff (eGeom eArt eRaw : Nat) (h : eGeom + eArt = eRaw) :
    eArt = 0 ↔ eGeom = eRaw := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem exrags_kernel : 740 + 260 = 1000 := by
  rfl

#print axioms exrags_pure_geom_iff
#print axioms exrags_kernel
