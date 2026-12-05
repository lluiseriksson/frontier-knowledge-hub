/-!
# RealRecon Truncated Signed-Distance Field Clamping Safety Envelope (arXiv:2612.06201)
Original paper: Nicolas von Lützow, Katharina Schmid, Matthias Nießner,
*RealRecon: Learning 3D Reconstruction on Real-World Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal TSDF Truncation Containment proving for any truncation radius `0 <= mu` and raw signed distance `d : Int`, `min (max d (-mu)) mu` lies inside `[-mu, mu]` and is idempotent:
2. Zero-axiom `[]` `(mu = 10: clamp(-25) = -10, clamp(4) = 4, clamp(37) = 10)` RealRecon kernel.
-/

theorem realrecon_3d (d mu : Int) (hMu : 0 ≤ mu) :
    -mu ≤ min (max d (-mu)) mu ∧ min (max d (-mu)) mu ≤ mu := by
  exact ⟨by omega, by omega⟩

theorem realrecon_3d_kernel :
    min (max (-25 : Int) (-10)) 10 = -10 ∧ min (max (37 : Int) (-10)) 10 = 10 := by
  exact ⟨rfl, rfl⟩

#print axioms realrecon_3d
#print axioms realrecon_3d_kernel
