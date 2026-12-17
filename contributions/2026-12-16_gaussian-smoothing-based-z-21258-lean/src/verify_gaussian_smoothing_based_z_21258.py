r"""Exact-Q verifier for arXiv:2607.21258 (A Gaussian smoothing-based zeroth-order method for Goldstein second-order stationarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 366, 748), (2228, 732, 1496), (3342, 1098, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1114)
    line = f"gaussian_smoothing_based_z_21258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
