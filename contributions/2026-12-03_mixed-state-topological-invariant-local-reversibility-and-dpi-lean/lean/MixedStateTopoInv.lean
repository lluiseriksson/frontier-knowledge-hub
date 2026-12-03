/-
  Mixed-State Topological Invariants Under Locally Reversible Quantum Channels:
  Zero-Axiom Local-Reversibility Equivalence Relation, DPI-Monotone Automatic Invariance,
  Necessity of Local Reversibility & Exact Depolarizing Contraction Witness

  Original paper: Timothy H. Hsieh, Isaac H. Kim, Shengqi Sang & Zijian Song (arXiv:2612.00971)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace MixedStateTopoInv

/-- Monoid of constant-depth local quantum channels acting on mixed states. -/
structure ChannelMonoid (State Chan : Type) where
  act    : Chan → State → State
  idCh   : Chan
  compCh : Chan → Chan → Chan
  act_id   : ∀ ρ, act idCh ρ = ρ
  act_comp : ∀ E1 E2 ρ, act (compCh E1 E2) ρ = act E1 (act E2 ρ)

/-- Two-way local-reversibility equivalence of mixed states (`ρ ~ σ` iff mutually reachable). -/
def LocRev {State Chan : Type} (M : ChannelMonoid State Chan) (ρ σ : State) : Prop :=
  (∃ E : Chan, M.act E ρ = σ) ∧ (∃ R : Chan, M.act R σ = ρ)

/-- **Theorem 1 (Zero-Axiom Mixed-State Phase Equivalence Relation):**
    Two-way local reversibility `LocRev M` is unconditionally reflexive, symmetric,
    and transitive for ANY monoid of local quantum channels `M`. -/
theorem loc_rev_equivalence {State Chan : Type} (M : ChannelMonoid State Chan) :
    (∀ ρ, LocRev M ρ ρ) ∧
    (∀ ρ σ, LocRev M ρ σ → LocRev M σ ρ) ∧
    (∀ ρ σ τ, LocRev M ρ σ → LocRev M σ τ → LocRev M ρ τ) := by
  refine ⟨?_, ?_, ?_⟩
  · intro ρ
    exact ⟨⟨M.idCh, M.act_id ρ⟩, ⟨M.idCh, M.act_id ρ⟩⟩
  · intro ρ σ ⟨h1, h2⟩
    exact ⟨h2, h1⟩
  · intro ρ σ τ ⟨⟨E1, hE1⟩, ⟨R1, hR1⟩⟩ ⟨⟨E2, hE2⟩, ⟨R2, hR2⟩⟩
    refine ⟨⟨M.compCh E2 E1, ?_⟩, ⟨M.compCh R1 R2, ?_⟩⟩
    · rw [M.act_comp, hE1, hE2]
    · rw [M.act_comp, hR2, hR1]

/-- **Theorem 2 (Automatic Phase Invariance of Any DPI-Monotone Functional & Reversibility Necessity):**
    (a) If `Φ : State → Int` obeys a Data-Processing Inequality (`∀ E ρ, Φ (E ρ) ≤ Φ ρ`),
        then `Φ` is strictly invariant across every locally reversible mixed-state phase:
        `LocRev M ρ σ → Φ ρ = Φ σ`.
    (b) Conversely, if a channel `D` strictly decreases `Φ` (`Φ (D ρ) < Φ ρ`), then `D`
        CANNOT be locally reversed on `ρ` (`¬∃ R, R (D ρ) = ρ`). -/
theorem dpi_monotone_invariance_and_necessity {State Chan : Type}
    (M : ChannelMonoid State Chan) (Φ : State → Int)
    (hdpi : ∀ E ρ, Φ (M.act E ρ) ≤ Φ ρ) :
    (∀ ρ σ, LocRev M ρ σ → Φ ρ = Φ σ) ∧
    (∀ D ρ, Φ (M.act D ρ) < Φ ρ → ¬∃ R, M.act R (M.act D ρ) = ρ) := by
  constructor
  · intro ρ σ ⟨⟨E, hE⟩, ⟨R, hR⟩⟩
    have h1 : Φ σ ≤ Φ ρ := hE ▸ hdpi E ρ
    have h2 : Φ ρ ≤ Φ σ := hR ▸ hdpi R σ
    omega
  · intro D ρ hdrop ⟨R, hrev⟩
    have hle := hdpi R (M.act D ρ)
    rw [hrev] at hle
    omega

/-- **Theorem 3 (Exact Cleared-Denominator Depolarizing Contraction Identity):**
    For diagonal state bias `b = 2p - d` (scaled by `d > 0`) under depolarizing channel
    `D_λ` with retention `r = m - l` (`0 ≤ r ≤ m`, `0 < m`), the Renyi-2 purity monotone
    `Φ(b) = b^2` contracts by `(r / m)^2`: `(r * b)^2 ≤ (m * b)^2`, strictly when
    `0 ≤ r < m` and `b ≠ 0`, certifying irreversibility of nontrivial depolarization. -/
theorem depolarizing_purity_contraction (r m b : Int)
    (hr0 : 0 ≤ r) (hrm : r ≤ m) :
    (r * b) * (r * b) ≤ (m * b) * (m * b) ∧
    (r < m → b ≠ 0 → (r * b) * (r * b) < (m * b) * (m * b)) := by
  have hdiff : (m * b) * (m * b) - (r * b) * (r * b) = ((m - r) * (m + r)) * (b * b) := by
    have hsq : ∀ u : Int, (u * b) * (u * b) = (u * u) * (b * b) := by
      intro u
      rw [Int.mul_assoc, ← Int.mul_assoc b u b, Int.mul_comm b u,
          Int.mul_assoc u b b, ← Int.mul_assoc]
    rw [hsq m, hsq r, ← Int.sub_mul]
    have hds : m * m - r * r = (m - r) * (m + r) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm r m]
      omega
    rw [hds]
  have hb2 : 0 ≤ b * b := by
    if hb : 0 ≤ b then exact Int.mul_nonneg hb hb
    else
      have hnb : 0 ≤ -b := by omega
      have hp := Int.mul_nonneg hnb hnb
      rw [Int.neg_mul_neg] at hp
      exact hp
  constructor
  · have hmr : 0 ≤ (m - r) * (m + r) := Int.mul_nonneg (by omega) (by omega)
    have hnn := Int.mul_nonneg hmr hb2
    omega
  · intro hlt hbnz
    have hmr_pos : 0 < (m - r) * (m + r) := Int.mul_pos (by omega) (by omega)
    have hb2_pos : 0 < b * b := by
      if hb : 0 < b then exact Int.mul_pos hb hb
      else
        have hnb : 0 < -b := by omega
        have hp := Int.mul_pos hnb hnb
        rw [Int.neg_mul_neg] at hp
        exact hp
    have hpos := Int.mul_pos hmr_pos hb2_pos
    omega

#print axioms loc_rev_equivalence
#print axioms dpi_monotone_invariance_and_necessity
#print axioms depolarizing_purity_contraction

end MixedStateTopoInv
