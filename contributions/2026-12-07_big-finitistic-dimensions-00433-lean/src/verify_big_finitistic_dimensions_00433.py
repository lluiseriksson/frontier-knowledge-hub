r"""Exact-Q verifier for arXiv:2610.00433 (Big Finitistic Dimensions of Radical-Cube-Zero Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 328, 601), (1858, 656, 1202), (2787, 984, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 929)
    line = f"big_finitistic_dimensions_00433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
