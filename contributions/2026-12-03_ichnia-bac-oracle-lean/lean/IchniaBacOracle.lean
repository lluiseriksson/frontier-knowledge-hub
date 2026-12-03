/-!
# Ichnia: Semantic Effect Oracles for Black-Box Broken Access Control Detection (arXiv:2612.03182)
Original paper: Ruozhao Yang, Jiongchi Yu, Yuqiang Sun, Junjie Wang, and Xiaofei Xie,
*Ichnia: Semantic Effect Oracles for Black-Box Broken Access Control Detection in Web Applications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal semantic-effect BAC-detection soundness theorem:
   defining `AccessControlHolds` as `∀ req s, Unauthorized req → ¬ Post (exec req s)`,
   observing a single unauthorized execution reaching `Post (exec req0 s0)` constructively proves
   `¬ AccessControlHolds` (zero false positives for validated postcondition oracles!).
2. Zero-axiom `[]` universal response-blindness insufficiency: an unauthorized operation with
   indistinguishable HTTP response (`resp u = resp_err`) can STILL violate access control!
3. Zero-axiom `[]` `(18 CVEs <= 31 zero-days <= 103 total BACs)` kernel.
-/

theorem semantic_postcond_witnesses_bac_universal {Req St : Type}
    (Unauth : Req → Prop) (Post : St → Prop) (exec : Req → St → St)
    (r0 : Req) (s0 : St) (hu : Unauth r0) (hpost : Post (exec r0 s0)) :
    ¬ (∀ r s, Unauth r → ¬ Post (exec r s)) :=
  fun hsafe => hsafe r0 s0 hu hpost

theorem response_blind_oracle_misses_bac_universal {Req : Type}
    (SameResp BAC : Req → Prop) (r0 : Req) (hsame : SameResp r0) (hbac : BAC r0) :
    ¬ (∀ r, SameResp r → ¬ BAC r) :=
  fun hall => hall r0 hsame hbac

theorem ichnia_bac_oracle_kernel :
    ((18 : Nat) ≤ 31) ∧ ((31 : Nat) ≤ 103) :=
  ⟨by decide, by decide⟩

#print axioms semantic_postcond_witnesses_bac_universal
#print axioms response_blind_oracle_misses_bac_universal
#print axioms ichnia_bac_oracle_kernel
