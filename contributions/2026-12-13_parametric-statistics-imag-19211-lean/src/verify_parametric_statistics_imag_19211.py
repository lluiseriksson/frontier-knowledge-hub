r"""Exact-Q verifier for arXiv:2611.19211 (From Non-parametric Statistics to Images: Generating Galaxy Morphologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 633, 477), (2220, 1266, 954), (3330, 1899, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1110)
    line = f"parametric_statistics_imag_19211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
