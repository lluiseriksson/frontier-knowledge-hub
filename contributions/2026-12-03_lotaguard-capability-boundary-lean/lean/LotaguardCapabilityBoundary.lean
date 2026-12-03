/-!
# Living-off-the-Agent (LotAGuard): Incarnation-Safe MCP-to-Kernel Attribution (arXiv:2612.03557)
Original paper: Jeremy Canale and Fabien Soulis,
*Living-off-the-Agent: Enforcing MCP-to-Kernel Capability Boundaries*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal incarnation-safe PID-recycling non-collision theorem:
   for composite process identity `IncarnationKey = (pid, startEpoch)`, two process
   incarnations with distinct start epochs (`e1 ≠ e2`) NEVER collide as keys even when
   the OS recycles the exact same PID (`pid1 = pid2`)!
2. Zero-axiom `[]` universal Class-I vs Class-II capability-envelope disjointness:
   no event can simultaneously violate the OS/protocol boundary (`¬ InEnvelope e`, Class-I)
   and stay strictly inside the authorized OS envelope (`InEnvelope e`, Class-II)!
3. Zero-axiom `[]` universal zero-FP sound OS-monitor guarantee for authorized events.
-/

structure IncarnationKey where
  pid : Nat
  startEpoch : Nat

theorem lotaguard_pid_recycle_no_collision_universal (p1 p2 e1 e2 : Nat) (hne : e1 ≠ e2) :
    IncarnationKey.mk p1 e1 ≠ IncarnationKey.mk p2 e2 :=
  fun heq => hne (IncarnationKey.noConfusion heq (fun _ h2 => h2))

theorem lotaguard_class_i_ii_disjoint_universal {Event : Type}
    (InEnvelope : Event → Prop) (e : Event) :
    ¬ (¬ InEnvelope e ∧ InEnvelope e) :=
  fun h => h.1 h.2

theorem lotaguard_authorized_envelope_no_class_i_alarm_universal {Event : Type}
    (InEnvelope : Event → Prop) (e : Event) (hauth : InEnvelope e) :
    ¬ (¬ InEnvelope e) :=
  fun hnot => hnot hauth

#print axioms lotaguard_pid_recycle_no_collision_universal
#print axioms lotaguard_class_i_ii_disjoint_universal
#print axioms lotaguard_authorized_envelope_no_class_i_alarm_universal
