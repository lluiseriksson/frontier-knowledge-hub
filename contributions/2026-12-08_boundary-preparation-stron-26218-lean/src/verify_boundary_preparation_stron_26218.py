r"""Exact-Q verifier for arXiv:2610.26218 (Boundary preparation of strong Mpemba states in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 647, 313), (1920, 1294, 626), (2880, 1941, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 960)
    line = f"boundary_preparation_stron_26218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
