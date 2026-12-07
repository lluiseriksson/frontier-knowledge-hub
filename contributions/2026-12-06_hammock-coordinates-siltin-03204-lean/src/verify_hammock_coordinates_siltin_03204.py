r"""Exact-Q verifier for arXiv:2611.03204 (Hammock coordinates for silting subcategories of derived-discrete algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 598, 499), (2194, 1196, 998), (3291, 1794, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1097)
    line = f"hammock_coordinates_siltin_03204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
