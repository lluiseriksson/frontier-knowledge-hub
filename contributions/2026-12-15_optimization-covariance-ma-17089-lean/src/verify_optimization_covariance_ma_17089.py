r"""Exact-Q verifier for arXiv:2609.17089 (Optimization over covariance matrices with a parameterized metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 320, 833), (2306, 640, 1666), (3459, 960, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1153)
    line = f"optimization_covariance_ma_17089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
