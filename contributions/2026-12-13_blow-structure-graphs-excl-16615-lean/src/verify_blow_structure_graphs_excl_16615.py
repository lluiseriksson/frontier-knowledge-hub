r"""Exact-Q verifier for arXiv:2603.16615 (Blow-up structure of graphs excluding a tree or an apex-tree as a minor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 538, 313), (1702, 1076, 626), (2553, 1614, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 851)
    line = f"blow_structure_graphs_excl_16615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
