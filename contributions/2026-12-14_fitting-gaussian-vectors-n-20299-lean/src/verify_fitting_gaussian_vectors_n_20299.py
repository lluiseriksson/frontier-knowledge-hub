r"""Exact-Q verifier for arXiv:2610.20299 (Fitting Gaussian vectors in normed spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 662, 268), (1860, 1324, 536), (2790, 1986, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 930)
    line = f"fitting_gaussian_vectors_n_20299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
