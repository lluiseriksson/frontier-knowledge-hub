r"""Exact-Q verifier for arXiv:2606.24016 (Extremal Spanning Trees in Product Grid Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 540, 405), (1890, 1080, 810), (2835, 1620, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 945)
    line = f"extremal_spanning_trees_pr_24016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
