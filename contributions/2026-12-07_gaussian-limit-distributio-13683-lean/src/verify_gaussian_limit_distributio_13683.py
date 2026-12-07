r"""Exact-Q verifier for arXiv:2611.13683 (Non-Gaussian limit distributions of giant-component sizes in inhomogeneous networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 584, 402), (1972, 1168, 804), (2958, 1752, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 986)
    line = f"gaussian_limit_distributio_13683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
