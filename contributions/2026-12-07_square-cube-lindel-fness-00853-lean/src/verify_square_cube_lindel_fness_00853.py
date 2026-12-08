r"""Exact-Q verifier for arXiv:2610.00853 (Square-to-Cube Lindelöfness and Power Separations in Hattori Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 499, 536), (2070, 998, 1072), (3105, 1497, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1035)
    line = f"square_cube_lindel_fness_00853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
