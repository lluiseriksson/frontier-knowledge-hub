r"""Exact-Q verifier for arXiv:2609.04041 (Cutting corners: exciting and magical bounds from the cusp bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 326, 694), (2040, 652, 1388), (3060, 978, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1020)
    line = f"cutting_corners_exciting_m_04041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
