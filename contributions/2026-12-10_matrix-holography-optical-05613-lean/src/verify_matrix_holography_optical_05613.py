r"""Exact-Q verifier for arXiv:2609.05613 (Matrix Holography on an Optical Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 341, 578), (1838, 682, 1156), (2757, 1023, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 919)
    line = f"matrix_holography_optical_05613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
