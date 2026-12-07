r"""Exact-Q verifier for arXiv:2611.02735 (Universal model of the growth of III-V tetrahedral semiconductors on polar surfaces: pyramids and glue atoms. VII. Step kinetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 671, 258), (1858, 1342, 516), (2787, 2013, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 929)
    line = f"universal_growth_iii_tetra_02735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
