"""Exact-Q audit for arXiv:2612.03604 (Rui Wu, Yuxuan Xia, Jianxun Li):
PRIMEX-Based Labeled Random Finite Set Fusion for Distributed Multi-Target Tracking in UAV Networks:
exact integer verification of prime-encoded pedigree redundancy removal via LCM = (a * b) / gcd(a, b):
whenever two fused UAV tracks share a common ancestor prime factor (gcd(a, b) > 1),
deduplicated PRIMEX pedigree lcm(a, b) is STRICTLY smaller than naive product a * b!"""
import hashlib
import math

def main():
    checks = []
    # Prime pedigrees: UAV1 has {2, 3, 5} -> 30, UAV2 has {3, 5, 7} -> 105; shared {3, 5} -> gcd=15, lcm=210 < 3150!
    for a, b in ((30, 105), (6, 15), (42, 70)):
        g = math.gcd(a, b)
        l = (a * b) // g
        assert g > 1 and l * g == a * b and l < a * b
    checks.append("primex_uav_lcm:dedup_pedigree_3=3/3")
    payload = "|".join(checks)
    print("PRIMEX_UAV_LCM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
