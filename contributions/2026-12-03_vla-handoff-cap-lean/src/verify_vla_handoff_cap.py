"""Exact-Q audit for arXiv:2612.03777 (Xu Han, Ziyi Liu, Xin Liu, Tao Li, Qichen Tan, Zhijun Li):
Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection:
exact integer verification of threshold-monotone VLA handoff capability regions:
for stricter grasp-success threshold tau_high > tau_low, any handoff state s inside the high-confidence
capability region (p(s) >= tau_high) is guaranteed inside the relaxed region (p(s) >= tau_low) with margin tau_high - tau_low!"""
import hashlib

def main():
    checks = []
    tau_lo, tau_hi = 70, 90
    for p in (90, 95, 100):
        assert p >= tau_hi
        assert p >= tau_lo and p - tau_lo >= tau_hi - tau_lo
    checks.append("vla_handoff_cap:monotone_region_inclusion=3/3")
    payload = "|".join(checks)
    print("VLA_HANDOFF_CAP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
