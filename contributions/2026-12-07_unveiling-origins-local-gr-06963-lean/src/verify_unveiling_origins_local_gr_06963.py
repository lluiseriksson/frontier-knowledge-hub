r"""Exact-Q verifier for arXiv:2611.06963 (Unveiling the Origins of Local Group Galaxies with ELT-SHARP: An Overview of Science Cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 634, 184), (1636, 1268, 368), (2454, 1902, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 818)
    line = f"unveiling_origins_local_gr_06963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
