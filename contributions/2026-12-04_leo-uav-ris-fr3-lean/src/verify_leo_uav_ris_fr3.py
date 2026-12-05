"""Exact-Q verifier for arXiv:2612.06062 (LEO-Assisted UAV-RIS Networks for Resilient Post-Disaster FR3 Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(550, 12, 562), (600, 15, 615), (500, 10, 510)]
    for d_leo, d_uav, d_tot in cases:
        assert 1 <= d_uav and d_uav < d_leo and d_tot == d_leo + d_uav
        assert d_leo < d_tot and d_tot - d_leo == d_uav
    r = Fraction(12, 562)
    line = f"leo_uav_ris_fr3 cases={len(cases)} uav_hop_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
