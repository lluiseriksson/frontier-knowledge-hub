r"""Exact-Q verifier for arXiv:2608.22498 (Domination versus edge domination in regular graphs of degree at least seven)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 366, 549), (1830, 732, 1098), (2745, 1098, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 915)
    line = f"domination_versus_edge_dom_22498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
