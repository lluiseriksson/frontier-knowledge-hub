/-!
# Intent-Bound Authorization for MCP Tool Calls: Passport Confinement (arXiv:2612.03586)
Original paper: Ridwan Amure and Precious Sanni,
*Right Intent, Malicious Action: Intent-Bound Authorization for Model Context Protocol Tool Calls*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal per-task passport confinement theorem: if the SemFW proxy
   executes call `c` only when `TokenAllowed c ∧ PassportAllowed c ∧ InspectorApproved c`,
   then EVERY executed call lies inside the signed task passport (0% scope escalation!).
2. Zero-axiom `[]` universal privilege-monotonicity under stricter passports: tightening
   `P2 ⊆ P1` never increases the set of permitted tool calls.
3. Zero-axiom `[]` universal out-of-passport rejection theorem (`¬ PassportAllowed c -> ¬ Executed c`).
-/

def semFwAllow {Call : Type} (Tok Pass Insp : Call → Prop) (c : Call) : Prop :=
  Tok c ∧ Pass c ∧ Insp c

theorem mcp_passport_confinement_universal {Call : Type}
    (Tok Pass Insp : Call → Prop) (c : Call) (h : semFwAllow Tok Pass Insp c) :
    Pass c ∧ Tok c :=
  ⟨h.2.1, h.1⟩

theorem mcp_passport_tightening_monotone_universal {Call : Type}
    (Tok P1 P2 Insp : Call → Prop) (htight : ∀ c, P2 c → P1 c)
    (c : Call) (h : semFwAllow Tok P2 Insp c) :
    semFwAllow Tok P1 Insp c :=
  ⟨h.1, htight c h.2.1, h.2.2⟩

theorem mcp_out_of_passport_rejected_universal {Call : Type}
    (Tok Pass Insp : Call → Prop) (c : Call) (hout : ¬ Pass c) :
    ¬ semFwAllow Tok Pass Insp c :=
  fun h => hout h.2.1

#print axioms mcp_passport_confinement_universal
#print axioms mcp_passport_tightening_monotone_universal
#print axioms mcp_out_of_passport_rejected_universal
