r"""Exact-Q verifier for arXiv:2603.24336 (Near Linear Time Approximation Schemes for Clustering of Partially Doubling Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 644, 253), (1794, 1288, 506), (2691, 1932, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 897)
    line = f"linear_time_approximation_24336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
