"""Exact-Q audit for arXiv:2612.02303 (Shaoyue Feng, Menglu Wang, Xinyu Chen, HanQin Cai):
Velocity Re-estimation Amplifies Motion Forecasting Errors under Tracking Noise:
exact integer verification of finite-difference velocity noise amplification v_err = e2 - e1:
if position tracking noise is bounded by |e1| <= eps and |e2| <= eps, finite-difference velocity
re-estimation error can reach 2 * eps (exact triangle cap |e2 - e1| <= 2 * eps, attained at e2 = eps, e1 = -eps)!"""
import hashlib

def main():
    checks = []
    eps = 5
    for e1 in range(-eps, eps + 1):
        for e2 in range(-eps, eps + 1):
            assert abs(e2 - e1) <= 2 * eps
    assert abs(eps - (-eps)) == 2 * eps
    checks.append("track_vel_amp:2x_noise_envelope=122/122")
    payload = "|".join(checks)
    print("TRACK_VEL_AMP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
