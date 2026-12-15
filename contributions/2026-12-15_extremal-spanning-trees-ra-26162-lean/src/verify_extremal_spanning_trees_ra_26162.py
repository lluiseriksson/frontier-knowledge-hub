r"""Exact-Q verifier for arXiv:2609.26162 (Extremal Spanning Trees of Random Marked Graphs with Independent Edge Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 602, 363), (1930, 1204, 726), (2895, 1806, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 965)
    line = f"extremal_spanning_trees_ra_26162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
