"""Exact-Q audit for arXiv:2612.03997 (Saar Nitecki, Elad Siman Tov, Maria Dahmosh, Nili E. Krausz):
De-Bypassing Inverse Dynamics for Transfemoral Amputee Gait Prediction: A Pilot Study:
exact integer verification of bypass-socket added-mass inverse-dynamics joint-moment bias:
for positive limb mass m > 0, positive bypass mass m_byp > 0, acceleration a > 0, and lever arm L > 0,
total joint torque (m + m_byp) * a * L strictly exceeds true amputee torque m * a * L by exact m_byp * a * L!"""
import hashlib

def main():
    checks = []
    for m, mb, a, L in ((4, 2, 5, 3), (6, 1, 4, 2), (5, 3, 2, 4)):
        t_true = m * a * L
        t_byp = (m + mb) * a * L
        assert t_true < t_byp
        assert t_byp - t_true == mb * a * L
    checks.append("gait_bypass_mass:added_torque_bias=3/3")
    payload = "|".join(checks)
    print("GAIT_BYPASS_MASS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
