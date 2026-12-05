/-!
# EvEgoIMU Event-Camera and Inertial Bimodal Observation-Rate Fusion (arXiv:2612.06320)
Original paper: Wataru Ikeda, Ryosuke Hori, Mariko Isogawa, Vladislav Golyanik,
*EvEgoIMU: Event-based Egocentric-Inertial 3D Human Motion Capture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bimodal Sensor-Rate Dominance proving combining positive inertial rate `1 <= fImu` and asynchronous event stream `1 <= fEv` over duration `T >= 1` yields total observations `T * (fImu + fEv) = T * fImu + T * fEv` strictly exceeding either modality:
2. Zero-axiom `[]` `(10 * (200 + 1000) = 12000 > 10000)` EvEgoIMU kernel.
-/

theorem evegoimu_mocap (T fImu fEv : Nat) (hT : 1 ≤ T) (hI : 1 ≤ fImu) (hE : 1 ≤ fEv) :
    T * (fImu + fEv) = T * fImu + T * fEv ∧ T * max fImu fEv < T * (fImu + fEv) := by
  exact ⟨Nat.mul_add T fImu fEv, Nat.mul_lt_mul_of_pos_left (by omega) (by omega)⟩

theorem evegoimu_mocap_kernel :
    10 * (200 + 1000) = 10 * 200 + 10 * 1000 ∧ 10 * max 200 1000 < 10 * (200 + 1000) := by
  exact ⟨rfl, by decide⟩

#print axioms evegoimu_mocap
#print axioms evegoimu_mocap_kernel
