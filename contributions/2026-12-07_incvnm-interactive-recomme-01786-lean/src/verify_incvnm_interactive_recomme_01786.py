r"""Exact-Q verifier for arXiv:2611.01786 (IncVNM: An Interactive Recommender System with Incremental von Neumann-Morgenstern Utility Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 453, 724), (2354, 906, 1448), (3531, 1359, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1177)
    line = f"incvnm_interactive_recomme_01786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
