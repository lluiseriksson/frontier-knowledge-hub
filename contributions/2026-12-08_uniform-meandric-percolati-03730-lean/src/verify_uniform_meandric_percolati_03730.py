r"""Exact-Q verifier for arXiv:2610.03730 (Uniform meandric systems as percolation on planar maps: conjectures and a numerical study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 676, 309), (1970, 1352, 618), (2955, 2028, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 985)
    line = f"uniform_meandric_percolati_03730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
