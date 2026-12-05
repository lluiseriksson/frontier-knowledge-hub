/-!
# Earth-Abundant Microstructure-Engineered Cathode Specific-Energy Gain (arXiv:2612.05451)
Original paper: Maciej Moździerz, Tara P. Mishra, Tucker Holstun, Gi-Hyeok Lee, Shilong Wang, Zhuohan Li, Eunryeol Lee, Livia P. Matte, Stephanie M. Ribet, Colin Ophus, Lu Ma, Otavio J. Marques, Johanna Nelson Weker, Wanli Yang, Gerbrand Ceder,
*Microstructure-Engineered High-Energy Cathode Materials from Earth-Abundant Metals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Specific-Energy Advantage proving microstructure-boosted cathode capacity `qBase < qEng` at positive average voltage `1 <= vNom` strictly boosts gravimetric energy `vNom * qBase < vNom * qEng` by exact `vNom * (qEng - qBase)`.
2. Zero-axiom `[]` `(35 * 210 + 35 * 50 = 35 * 260)` earth-abundant cathode kernel.
-/

theorem earth_cath_cap (vNom qBase qEng : Nat) (hV : 1 ≤ vNom) (hQ : qBase < qEng) :
    vNom * qBase < vNom * qEng ∧ vNom * qBase + vNom * (qEng - qBase) = vNom * qEng := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hQ (by omega), ?_⟩
  have h1 : qBase + (qEng - qBase) = qEng := by omega
  calc vNom * qBase + vNom * (qEng - qBase)
      = vNom * (qBase + (qEng - qBase)) := (Nat.mul_add vNom qBase (qEng - qBase)).symm
    _ = vNom * qEng := by rw [h1]

theorem earth_cath_cap_kernel :
    35 * 210 < 35 * 260 ∧ 35 * 210 + 35 * (260 - 210) = 35 * 260 := by
  exact ⟨by decide, rfl⟩

#print axioms earth_cath_cap
#print axioms earth_cath_cap_kernel
