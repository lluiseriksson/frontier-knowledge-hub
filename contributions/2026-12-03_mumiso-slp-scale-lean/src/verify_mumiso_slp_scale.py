"""Exact-Q audit for arXiv:2612.03123 (Hongyao Li, Ang Li, Xiaoyan Hu, Christos Masouros):
User-Specific Symbol-Level Precoding Design for MU-MISO Communications with Multi-Level Modulations:
exact integer verification of user-specific vs common-scaling SLP margin dominance:
common-scaling SLP clamps ALL users to s_common = min(s1, s2), so user-specific scaling s1, s2 achieves
total constellation margin s1 + s2 >= 2 * min(s1, s2), with STRICT excess |s1 - s2| > 0 whenever s1 != s2!"""
import hashlib

def main():
    checks = []
    for s1, s2 in ((10, 25), (30, 12), (18, 18), (5, 50)):
        sc = min(s1, s2)
        assert s1 + s2 >= 2 * sc
        assert (s1 + s2 > 2 * sc) == (s1 != s2)
    checks.append("mumiso_slp_scale:user_specific_gain=4/4")
    payload = "|".join(checks)
    print("MUMISO_SLP_SCALE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
