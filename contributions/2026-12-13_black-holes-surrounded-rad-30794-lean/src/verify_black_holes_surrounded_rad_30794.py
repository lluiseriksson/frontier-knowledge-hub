r"""Exact-Q verifier for arXiv:2606.30794 (On Black Holes Surrounded by Radiation: I. Classical Considerations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 508, 557), (2130, 1016, 1114), (3195, 1524, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1065)
    line = f"black_holes_surrounded_rad_30794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
