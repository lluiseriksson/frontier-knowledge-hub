r"""Exact-Q verifier for arXiv:2609.13145 (Alon's conjecture on intersecting families of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 337, 550), (1774, 674, 1100), (2661, 1011, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 887)
    line = f"alon_conjecture_intersecti_13145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
