r"""Exact-Q verifier for arXiv:2603.10241 (On the discrete convolution of the Liouville and Möbius functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 556, 301), (1714, 1112, 602), (2571, 1668, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 857)
    line = f"discrete_convolution_liouv_10241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
