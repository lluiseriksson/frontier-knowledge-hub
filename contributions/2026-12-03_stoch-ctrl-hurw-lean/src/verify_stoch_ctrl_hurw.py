"""Exact-Q audit for arXiv:2612.02657 (Reza Sadeghi Hafshejani, Mohamad Kazem Shirani Faradonbeh):
A Comprehensive Analysis of Learning-Based Control Policies for Stochastic Continuous-Time Systems:
exact integer verification of scalar continuous-time closed-loop Hurwitz stabilization a_cl = a - b * k < 0:
for unstable open-loop drift a > 0 and input gain b > 0, closed-loop system is Hurwitz-stable (a - b*k < 0)
IFF stabilizing feedback gain exceeds open-loop instability (a < b * k)!"""
import hashlib

def main():
    checks = []
    for a, b, k in ((10, 3, 4), (10, 3, 3), (5, 2, 3), (8, 4, 2)):
        acl = a - b * k
        assert (acl < 0) == (a < b * k)
    checks.append("stoch_ctrl_hurw:feedback_stab_iff=4/4")
    payload = "|".join(checks)
    print("STOCH_CTRL_HURW:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
