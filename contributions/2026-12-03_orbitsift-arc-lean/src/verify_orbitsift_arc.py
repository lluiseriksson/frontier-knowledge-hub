"""Exact-Q audit for arXiv:2612.01499 (Gioele Cerati):
OrbitSift: Linking, Vetting and Archival Extension of Outer Solar System Orbits from Single-Night Catalogue Detections:
exact rational verification of multi-year archival orbit-arc angular-rate uncertainty sigma_v = sigma_pos / T:
extending orbital arc baseline from T_short to T_long > T_short (with fixed astrometric error sigma > 0)
STRICTLY tightens proper-motion uncertainty sigma / T_long < sigma / T_short!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    sig = Fraction(50)  # mas astrometric uncertainty
    for Ts, Tl in ((30, 365), (90, 1095), (10, 100)):
        assert 0 < sig / Tl < sig / Ts
    checks.append("orbitsift_arc:baseline_precision_gain=3/3")
    payload = "|".join(checks)
    print("ORBITSIFT_ARC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
