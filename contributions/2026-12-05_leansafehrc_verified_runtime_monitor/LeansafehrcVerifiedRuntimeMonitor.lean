/-
Cycle #571 — Formalization of executable runtime safety monitoring, policy soundness,
safe continuation, risk escalation monotonicity, and minimal intervention from
Adnan Rashid, "LeanSafeHRC: Verified Executable Runtime Safety Monitoring for Human-Robot
Collaboration" (arXiv:2611.37697).
Constructive Lean 4.36.0 module: 20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace LeansafehrcVerifiedRuntimeMonitor

inductive RiskLevel where
  | safe
  | warning
  | danger
  | emergency
  deriving DecidableEq

inductive MonitorAction where
  | continueOperation
  | reduceSpeed
  | protectiveStop
  | emergencyStop
  deriving DecidableEq

def riskRank : RiskLevel -> Nat
  | RiskLevel.safe => 0
  | RiskLevel.warning => 1
  | RiskLevel.danger => 2
  | RiskLevel.emergency => 3

def actionSeverity : MonitorAction -> Nat
  | MonitorAction.continueOperation => 0
  | MonitorAction.reduceSpeed => 1
  | MonitorAction.protectiveStop => 2
  | MonitorAction.emergencyStop => 3

def allowedBool (r : RiskLevel) (a : MonitorAction) : Bool :=
  riskRank r <= actionSeverity a

def minimumPermissibleAction : RiskLevel -> MonitorAction
  | RiskLevel.safe => MonitorAction.continueOperation
  | RiskLevel.warning => MonitorAction.reduceSpeed
  | RiskLevel.danger => MonitorAction.protectiveStop
  | RiskLevel.emergency => MonitorAction.emergencyStop

structure SafetyConfig where
  stopDist : Nat
  warnDist : Nat
  maxVel : Nat
  maxForce : Nat

structure HRCState where
  humanPresent : Bool
  dist : Nat
  vel : Nat
  force : Nat
  emergencySignal : Bool

def riskMax (r1 r2 : RiskLevel) : RiskLevel :=
  if riskRank r1 <= riskRank r2 then r2 else r1

def baseRisk (cfg : SafetyConfig) (s : HRCState) : RiskLevel :=
  if !s.humanPresent then RiskLevel.safe
  else if s.dist <= cfg.stopDist then RiskLevel.danger
  else if s.dist <= cfg.warnDist then RiskLevel.warning
  else RiskLevel.safe

def stepVel (cfg : SafetyConfig) (s : HRCState) (r : RiskLevel) : RiskLevel :=
  if s.vel > cfg.maxVel then riskMax r RiskLevel.warning else r

def stepForce (cfg : SafetyConfig) (s : HRCState) (r : RiskLevel) : RiskLevel :=
  if s.force > cfg.maxForce then riskMax r RiskLevel.danger else r

def stepEmerg (s : HRCState) (r : RiskLevel) : RiskLevel :=
  if s.emergencySignal then RiskLevel.emergency else r

def upgradeRisk (cfg : SafetyConfig) (s : HRCState) (r : RiskLevel) : RiskLevel :=
  stepEmerg s (stepForce cfg s (stepVel cfg s r))

def monitorRisk (cfg : SafetyConfig) (s : HRCState) : RiskLevel :=
  upgradeRisk cfg s (baseRisk cfg s)

def monitorAction (cfg : SafetyConfig) (s : HRCState) : MonitorAction :=
  minimumPermissibleAction (monitorRisk cfg s)

/-- 1. Action severity exactly matches risk rank for minimumPermissibleAction. -/
theorem t01_min_action_rank_eq (r : RiskLevel) :
    actionSeverity (minimumPermissibleAction r) = riskRank r := by
  cases r <;> rfl

/-- 2. Exact Boolean policy soundness: minimumPermissibleAction is always allowed. -/
theorem t02_min_action_allowed (r : RiskLevel) :
    allowedBool r (minimumPermissibleAction r) = true := by
  cases r <;> rfl

/-- 3. Theorem 1 (Policy Soundness): monitorAction is always allowed under monitorRisk. -/
theorem t03_policy_soundness (cfg : SafetyConfig) (s : HRCState) :
    allowedBool (monitorRisk cfg s) (monitorAction cfg s) = true :=
  t02_min_action_allowed (monitorRisk cfg s)

/-- 4. Theorem 2 forward (Safe Continuation): continueOperation implies safe risk. -/
theorem t04_safe_continuation_only_if_safe (cfg : SafetyConfig) (s : HRCState)
    (h : monitorAction cfg s = MonitorAction.continueOperation) :
    monitorRisk cfg s = RiskLevel.safe := by
  unfold monitorAction at h
  cases hr : monitorRisk cfg s with
  | safe => rfl
  | warning => rw [hr] at h; cases h
  | danger => rw [hr] at h; cases h
  | emergency => rw [hr] at h; cases h

/-- 5. Safe Continuation converse: safe risk yields continueOperation. -/
theorem t05_safe_implies_continue (cfg : SafetyConfig) (s : HRCState)
    (h : monitorRisk cfg s = RiskLevel.safe) :
    monitorAction cfg s = MonitorAction.continueOperation := by
  unfold monitorAction
  rw [h]
  rfl

/-- 6. Non-safe risk prevents continueOperation. -/
theorem t06_nonsafe_blocks_continue (cfg : SafetyConfig) (s : HRCState)
    (hne : monitorRisk cfg s = RiskLevel.safe -> False) :
    monitorAction cfg s = MonitorAction.continueOperation -> False :=
  fun h => hne (t04_safe_continuation_only_if_safe cfg s h)

/-- 7. Theorem 3 (Minimal Intervention): monitorAction has <= severity than every allowed action. -/
theorem t07_minimal_intervention (cfg : SafetyConfig) (s : HRCState) (a : MonitorAction)
    (hal : allowedBool (monitorRisk cfg s) a = true) :
    actionSeverity (monitorAction cfg s) <= actionSeverity a := by
  unfold monitorAction
  rw [t01_min_action_rank_eq]
  unfold allowedBool at hal
  exact of_decide_eq_true hal

/-- 8. Policy monotonicity in actions: higher severity actions remain allowed. -/
theorem t08_allowed_upward_action {r : RiskLevel} {a1 a2 : MonitorAction}
    (hal : allowedBool r a1 = true) (hsev : actionSeverity a1 <= actionSeverity a2) :
    allowedBool r a2 = true := by
  unfold allowedBool at *
  exact decide_eq_true (Nat.le_trans (of_decide_eq_true hal) hsev)

/-- 9. Policy antimonotonicity in risk: higher risk narrows allowed actions. -/
theorem t09_allowed_downward_risk {r1 r2 : RiskLevel} {a : MonitorAction}
    (hal : allowedBool r2 a = true) (hr : riskRank r1 <= riskRank r2) :
    allowedBool r1 a = true := by
  unfold allowedBool at *
  exact decide_eq_true (Nat.le_trans hr (of_decide_eq_true hal))

/-- 10. Emergency stop is universally allowed across every risk level. -/
theorem t10_emergency_stop_universal (r : RiskLevel) :
    allowedBool r MonitorAction.emergencyStop = true := by
  cases r <;> rfl

/-- 11. Emergency risk admits ONLY emergencyStop. -/
theorem t11_emergency_unique_action (a : MonitorAction)
    (hal : allowedBool RiskLevel.emergency a = true) :
    a = MonitorAction.emergencyStop := by
  cases a with
  | emergencyStop => rfl
  | continueOperation => cases hal
  | reduceSpeed => cases hal
  | protectiveStop => cases hal

/-- 12. riskMax is always at least its first argument in rank. -/
theorem t12_riskMax_le_left (r1 r2 : RiskLevel) :
    riskRank r1 <= riskRank (riskMax r1 r2) := by
  cases r1 <;> cases r2 <;> decide

/-- 13. riskMax is always at least its second argument in rank. -/
theorem t13_riskMax_le_right (r1 r2 : RiskLevel) :
    riskRank r2 <= riskRank (riskMax r1 r2) := by
  cases r1 <;> cases r2 <;> decide

/-- 14. Escalation monotonicity: upgradeRisk never reduces baseRisk rank. -/
theorem t14_upgradeRisk_monotone (cfg : SafetyConfig) (s : HRCState) (r : RiskLevel) :
    riskRank r <= riskRank (upgradeRisk cfg s r) := by
  have h1 : riskRank r <= riskRank (stepVel cfg s r) := by
    unfold stepVel
    split
    · exact t12_riskMax_le_left r RiskLevel.warning
    · exact Nat.le_refl _
  have h2 : riskRank (stepVel cfg s r) <= riskRank (stepForce cfg s (stepVel cfg s r)) := by
    unfold stepForce
    split
    · exact t12_riskMax_le_left _ RiskLevel.danger
    · exact Nat.le_refl _
  have h12 : riskRank r <= riskRank (stepForce cfg s (stepVel cfg s r)) :=
    Nat.le_trans h1 h2
  have h3 : riskRank r <= riskRank (stepEmerg s (stepForce cfg s (stepVel cfg s r))) := by
    unfold stepEmerg
    split
    · cases r <;> decide
    · exact h12
  exact h3

/-- 15. Emergency signal unconditionally overrides monitorRisk to emergency. -/
theorem t15_emergency_signal_override (cfg : SafetyConfig) (s : HRCState)
    (hem : s.emergencySignal = true) :
    monitorRisk cfg s = RiskLevel.emergency := by
  unfold monitorRisk upgradeRisk stepEmerg
  split
  · rfl
  · contradiction

/-- 16. Absent human keeps baseRisk safe regardless of distances. -/
theorem t16_absent_human_base_safe (cfg : SafetyConfig) (s : HRCState)
    (habs : s.humanPresent = false) :
    baseRisk cfg s = RiskLevel.safe := by
  unfold baseRisk
  rw [habs]
  rfl

/-- 17. Deterministic risk-to-action inverse recovers original risk rank. -/
theorem t17_risk_action_bijective_on_ranks (r1 r2 : RiskLevel)
    (h : minimumPermissibleAction r1 = minimumPermissibleAction r2) : r1 = r2 := by
  cases r1 <;> cases r2 <;> first | rfl | cases h

/-- 18. Case-study S1-S2 safe scenarios yield continueOperation under monitor. -/
theorem t18_case_study_s1_s2_witness :
    let cfg : SafetyConfig := { stopDist := 50, warnDist := 150, maxVel := 100, maxForce := 40 }
    let s1 : HRCState := { humanPresent := false, dist := 200, vel := 80, force := 20, emergencySignal := false }
    let s2 : HRCState := { humanPresent := true, dist := 200, vel := 80, force := 20, emergencySignal := false }
    monitorAction cfg s1 = MonitorAction.continueOperation /\
    monitorAction cfg s2 = MonitorAction.continueOperation := ⟨rfl, rfl⟩

/-- 19. Case-study S3-S6 warning/danger scenarios match Table 3 actions. -/
theorem t19_case_study_s3_s6_witness :
    let cfg : SafetyConfig := { stopDist := 50, warnDist := 150, maxVel := 100, maxForce := 40 }
    let s3 : HRCState := { humanPresent := true, dist := 120, vel := 80, force := 20, emergencySignal := false }
    let s4 : HRCState := { humanPresent := true, dist := 200, vel := 120, force := 20, emergencySignal := false }
    let s5 : HRCState := { humanPresent := true, dist := 40, vel := 80, force := 20, emergencySignal := false }
    let s6 : HRCState := { humanPresent := true, dist := 200, vel := 80, force := 60, emergencySignal := false }
    monitorAction cfg s3 = MonitorAction.reduceSpeed /\
    monitorAction cfg s4 = MonitorAction.reduceSpeed /\
    monitorAction cfg s5 = MonitorAction.protectiveStop /\
    monitorAction cfg s6 = MonitorAction.protectiveStop := ⟨rfl, rfl, rfl, rfl⟩

/-- 20. Case-study S7 emergency override forces emergencyStop. -/
theorem t20_case_study_s7_witness :
    let cfg : SafetyConfig := { stopDist := 50, warnDist := 150, maxVel := 100, maxForce := 40 }
    let s7 : HRCState := { humanPresent := true, dist := 200, vel := 80, force := 20, emergencySignal := true }
    monitorRisk cfg s7 = RiskLevel.emergency /\
    monitorAction cfg s7 = MonitorAction.emergencyStop := ⟨rfl, rfl⟩

end LeansafehrcVerifiedRuntimeMonitor
