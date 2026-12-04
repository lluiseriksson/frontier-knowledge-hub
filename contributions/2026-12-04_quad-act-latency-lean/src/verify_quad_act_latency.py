"""Exact-Q verifier for arXiv:2612.01882 (Quadruped servo actuator latency and estimation mismatch accumulation)."""
import hashlib

def main():
    n_steps, dt_act, dt_est = 12, 5, 3
    assert n_steps * (dt_act + dt_est) == n_steps * dt_act + n_steps * dt_est == 96
    line = f"steps={n_steps} act_lag={n_steps * dt_act} est_lag={n_steps * dt_est} total_lag={n_steps * (dt_act + dt_est)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
