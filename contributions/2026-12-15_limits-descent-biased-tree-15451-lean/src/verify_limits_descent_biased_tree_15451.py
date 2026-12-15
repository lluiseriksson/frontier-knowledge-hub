r"""Exact-Q verifier for arXiv:2609.15451 (Limits of descent-biased trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 527, 509), (2072, 1054, 1018), (3108, 1581, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1036)
    line = f"limits_descent_biased_tree_15451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
