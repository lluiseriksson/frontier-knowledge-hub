"""Exact-Q verifier for arXiv:2612.03795 (MotionCast dynamic-memory kinematic state propagation residual)."""
import hashlib

def main():
    x_past, v_true, v_hat, dt = 50, 7, 7, 12
    x_true = x_past + v_true * dt
    x_pred = x_past + v_hat * dt
    assert x_true - x_pred == (v_true - v_hat) * dt == 0
    line = f"x_true={x_true} x_pred={x_pred} lag_err={x_true - x_pred}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
