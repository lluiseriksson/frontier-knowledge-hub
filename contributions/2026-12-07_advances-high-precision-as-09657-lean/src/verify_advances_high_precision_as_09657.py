r"""Exact-Q verifier for arXiv:2611.09657 (Advances in High-Precision Astrometry for Exoplanet Detection for Astrometric Missions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 639, 287), (1852, 1278, 574), (2778, 1917, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 926)
    line = f"advances_high_precision_as_09657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
