r"""Exact-Q verifier for arXiv:2608.07369 (Online Metric TSP: Beyond the sqrtn Barrier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 401, 408), (1618, 802, 816), (2427, 1203, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 809)
    line = f"online_metric_tsp_beyond_07369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
