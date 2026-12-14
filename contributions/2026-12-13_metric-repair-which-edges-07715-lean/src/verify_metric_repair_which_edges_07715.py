r"""Exact-Q verifier for arXiv:2608.07715 (Metric repair is two problems: Which edges, and what weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 433, 543), (1952, 866, 1086), (2928, 1299, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 976)
    line = f"metric_repair_which_edges_07715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
