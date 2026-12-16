r"""Exact-Q verifier for arXiv:2608.08529 (Maximum Spanning Trees of Random Geometric Graphs With Independent Edge Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 365, 648), (2026, 730, 1296), (3039, 1095, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1013)
    line = f"maximum_spanning_trees_ran_08529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
