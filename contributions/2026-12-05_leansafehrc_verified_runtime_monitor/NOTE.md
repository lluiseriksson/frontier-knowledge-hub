# Cycle #571 — LeanSafeHRC: Verified Executable Runtime Safety Monitoring for HRC (`arXiv:2611.37697`)

- **Paper:** *LeanSafeHRC: Verified Executable Runtime Safety Monitoring for Human-Robot Collaboration*
- **Author:** Adnan Rashid (NUST SEECS, Islamabad)
- **arXiv ID:** `2611.37697` (`cs.LO`, local source `papers/2611_37697/SBMF_2026.tex`, 1342 lines)
- **Domain:** Formal Verification / Runtime Safety Monitoring / Executable Types (`Lean 4`)

## 1. Audited Monitoring Pipeline & Correctness Theorems

1. **Generic Layered Architecture (`Sec. 3`):**
   - Parameterized static `SafetyConfig alpha` (`stopDistance < warningDistance`, `maxVelocity`, `maxForce`) + dynamic `HRCState alpha` (`distance`, `velocity`, `interactionForce`, `humanPresence`, `emergencySignal`, `RobotMode`), feeding `riskLevel cfg s = upgradeRisk cfg s (baseRisk cfg s)`.
   - Independent total orderings (`Sec. 3.3`): `safe(0) < warning(1) < danger(2) < emergency(3)` for `RiskLevel` and `continueOperation(0) < reduceSpeed(1) < protectiveStop(2) < emergencyStop(3)` for `MonitorAction`.
2. **Upper-Triangular Runtime Policy (`Tab. 2`, `Sec. 4.3`):**
   - Boolean relation `allowedBool(r, a) <-> actionSeverity(a) >= riskRank(r)`, yielding `allowed(r, a)` and `permissibleActions(r)` monotone downward under risk escalation (`safe` allows all 4, `emergency` permits only `emergencyStop`).
3. **Machine-Checked Theorems Over Executable Monitor (`Sec. 5`):**
   - Canonical least-restrictive selector `minimumPermissibleAction(r)` maps rank $i \mapsto$ action severity $i$.
   - `Theorem 1 (Policy Soundness)` & `Corollary 1`: `allowed(monitorRisk c s, monitorAction c s)` holds universally.
   - `Theorem 2 (Safe Continuation)`: `monitorAction c s = continueOperation <-> monitorRisk c s = safe`.
   - `Theorem 3 (Minimal Intervention)`: $\forall a \in \mathrm{permissibleActions}(\mathrm{monitorRisk}(c, s)),\; \mathrm{actionSeverity}(\mathrm{monitorAction}(c, s)) \le \mathrm{actionSeverity}(a)$.
   - `Section 6 (Assembly Case Study, Tab. 3)`: Exhaustive validation of scenarios `S1–S7` across human presence/absence, proximity warning/danger, high velocity, high interaction force, and emergency override.

## 2. Verification Artifacts

- `verify_leansafehrc_verified_runtime_monitor.py`: Pure-stdlib zero-float exhaustive model checker over discrete grid of `SafetyConfig` and `HRCState` states (verifying `upgradeRisk` monotonicity, `allowedBool` lattice soundness, `Thm. 1`, `Thm. 2`, `Thm. 3` optimality against all 4 candidate actions, and `S1–S7` case study equivalence).
- `LeansafehrcVerifiedRuntimeMonitor.lean`: Executable + machine-checked zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
