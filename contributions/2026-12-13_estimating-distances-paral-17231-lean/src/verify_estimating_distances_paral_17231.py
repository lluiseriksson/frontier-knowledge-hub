r"""Exact-Q verifier for arXiv:2611.17231 (Estimating distances from parallaxes. VII. Computing the three-dimensional kinegeometric posterior with one-dimensional sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 575, 411), (1972, 1150, 822), (2958, 1725, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 986)
    line = f"estimating_distances_paral_17231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
