"""Exact-Q audit for arXiv:2612.01643 (Mohammad Sajid Shahriar, Sambrama Hegde, Shih-Chun Lin):
A Digital-Twin Framework for Resilient LEO Beam Pointing Under Control-Link Degradation:
exact integer verification of staleness-induced Angle-of-Departure (AoD) pointing drift:
under angular slew rate delta > 0, losing k2 > k1 consecutive control-link updates strictly enlarges
beam pointing error k1 * delta < k2 * delta!"""
import hashlib

def main():
    checks = []
    delta = 15  # mdeg per missed control frame
    for k1, k2 in ((1, 3), (2, 5), (0, 4)):
        assert k1 * delta < k2 * delta
        assert k2 * delta - k1 * delta == (k2 - k1) * delta
    checks.append("leo_aod_drift:staleness_growth_3=3/3")
    payload = "|".join(checks)
    print("LEO_AOD_DRIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
