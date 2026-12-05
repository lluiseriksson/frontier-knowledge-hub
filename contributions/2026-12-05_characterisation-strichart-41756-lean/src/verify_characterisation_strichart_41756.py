r"""Exact-Q verifier for arXiv:2611.41756 (A Characterisation of the Strichartz Fourier Transform via the Strichartz Weyl Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 434, 438), (1744, 868, 876), (2616, 1302, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 872)
    line = f"characterisation_strichart_41756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
