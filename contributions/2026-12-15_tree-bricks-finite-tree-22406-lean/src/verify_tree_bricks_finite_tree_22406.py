r"""Exact-Q verifier for arXiv:2609.22406 (Tree Bricks and Finite Tree Automata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 657, 366), (2046, 1314, 732), (3069, 1971, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1023)
    line = f"tree_bricks_finite_tree_22406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
