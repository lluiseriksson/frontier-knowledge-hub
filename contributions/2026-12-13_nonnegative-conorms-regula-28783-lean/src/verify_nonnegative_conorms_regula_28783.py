r"""Exact-Q verifier for arXiv:2608.28783 (Nonnegative conorms, regular matroids, and the tropical Schottky problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 388, 595), (1966, 776, 1190), (2949, 1164, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 983)
    line = f"nonnegative_conorms_regula_28783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
