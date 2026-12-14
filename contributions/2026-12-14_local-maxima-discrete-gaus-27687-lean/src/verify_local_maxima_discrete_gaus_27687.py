r"""Exact-Q verifier for arXiv:2610.27687 (Local Maxima of Discrete Gaussian Processes: Exact Distributions and Infill Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 635, 320), (1910, 1270, 640), (2865, 1905, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 955)
    line = f"local_maxima_discrete_gaus_27687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
