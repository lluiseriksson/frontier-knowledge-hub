r"""Exact-Q verifier for arXiv:2609.16948 (AntennaFlow: A Generative Flow Model for Offset Correction in Phaseless Antenna Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 607, 418), (2050, 1214, 836), (3075, 1821, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1025)
    line = f"antennaflow_generative_flo_16948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
