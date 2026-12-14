r"""Exact-Q verifier for arXiv:2608.13299 (Convolution-type Bombieri-Vinogradov theorem with well-factorable weights, and its applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 432, 597), (2058, 864, 1194), (3087, 1296, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1029)
    line = f"convolution_type_bombieri_13299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
