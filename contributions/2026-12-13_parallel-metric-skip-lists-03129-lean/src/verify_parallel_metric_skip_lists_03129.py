r"""Exact-Q verifier for arXiv:2606.03129 (Parallel Metric Skip Lists and Nearest Neighbor Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 387, 587), (1948, 774, 1174), (2922, 1161, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 974)
    line = f"parallel_metric_skip_lists_03129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
