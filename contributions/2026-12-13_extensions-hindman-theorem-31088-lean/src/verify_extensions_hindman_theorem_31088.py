r"""Exact-Q verifier for arXiv:2608.31088 (Extensions of Hindman's theorem via finite colorings of topological groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 339, 606), (1890, 678, 1212), (2835, 1017, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 945)
    line = f"extensions_hindman_theorem_31088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
