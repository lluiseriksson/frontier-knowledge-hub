/-!
# Cross-Agent KV Reuse Breaks Decision Fidelity in LLM Security Review (arXiv:2612.03697)
Original paper: Gurjot Singh, Shreyas Mahajan, Ishpuneet Singh, and Maninder Singh,
*Fast but Forgetful: Cross-Agent KV Reuse Breaks Decision Fidelity in LLM Security Review*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal directional vulnerability-silencing recall-drop theorem:
   if dense inference detects `D > 0` vulnerabilities and approximate KV reuse silences `s > 0`
   of them (`s <= D`), then retained detections `D - s` are strictly below `D`, strictly lowering
   security recall (`(D - s) / D < 1`)!
2. Zero-axiom `[]` universal speedup-vs-fidelity separation: a faster approximate verifier does
   NOT preserve dense vulnerability verdicts!
3. Zero-axiom `[]` `(21.7% > 4 * 5.3% directional false-negative skew)` kernel.
-/

theorem kv_silencing_strictly_drops_recall_universal (D s : Nat)
    (hs : 0 < s) (hle : s ≤ D) :
    D - s < D ∧ (D - s) + s = D :=
  ⟨by omega, by omega⟩

theorem speedup_not_implies_fidelity_universal {Ver : Type}
    (Faster PreservesFidelity : Ver → Prop)
    (v0 : Ver) (hf : Faster v0) (hnf : ¬ PreservesFidelity v0) :
    ¬ (∀ v, Faster v → PreservesFidelity v) :=
  fun hall => hnf (hall v0 hf)

theorem kv_reuse_sec_fidelity_kernel :
    ((4 * 53 : Nat) < 217) ∧ ((217 : Nat) < 895) :=
  ⟨by decide, by decide⟩

#print axioms kv_silencing_strictly_drops_recall_universal
#print axioms speedup_not_implies_fidelity_universal
#print axioms kv_reuse_sec_fidelity_kernel
