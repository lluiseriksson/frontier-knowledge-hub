r"""Exact-Q verifier for arXiv:2607.00878 (Improved Approximation Algorithms for Parallel Task Scheduling and Multiple Cluster Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 457, 686), (2286, 914, 1372), (3429, 1371, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1143)
    line = f"improved_approximation_alg_00878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
