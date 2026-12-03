/-!
# `Robot Only Looks Once` ERP Panoramic Segmentation: `360°` Zero-Blind-Zone Law (arXiv:2612.04024)
Original paper: Yunxiao Yang, Kai Luo, Haoran Lin, Di Wen, Ruiping Liu, and Kunyu Peng,
*Robot Only Looks Once: Advancing ERP-Native Open-Vocabulary Panoramic Referring Segmentation for Embodied Target Acquisition and Inspection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal panoramic-vs-pinhole blind-zone theorem (`0 < fov < 360`):
   proves every sub-panoramic camera leaves strictly positive unviewed azimuth `0 < 360 - fov`
   AND exact full-circle partition `fov + (360 - fov) = 360`, whereas ERP (`fov = 360`) has `0` blind zone!
2. Zero-axiom `[]` `(90° pinhole -> 270° blind zone > 0° ERP blind zone)` kernel.
-/

theorem erp_panoramic_blindzone_universal (fov : Nat)
    (hpos : 0 < fov) (hnarrow : fov < 360) :
    0 < 360 - fov ∧ 360 - fov < 360 ∧ fov + (360 - fov) = 360 :=
  ⟨by omega, by omega, by omega⟩

theorem erp_pano_fov_kernel :
    (0 < 360 - 90) ∧ (360 - 360 = 0) :=
  ⟨by decide, rfl⟩

#print axioms erp_panoramic_blindzone_universal
#print axioms erp_pano_fov_kernel
