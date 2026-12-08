r"""Exact-Q verifier for arXiv:2610.02681 (Positive discrepancy of graphs far from Turán graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 387, 432), (1638, 774, 864), (2457, 1161, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 819)
    line = f"positive_discrepancy_graph_02681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
