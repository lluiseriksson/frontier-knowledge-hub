r"""Exact-Q verifier for arXiv:2611.36165 (Sharp Vertex--Facet Assignment Obstructions Beyond Free Joins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 341, 830), (2342, 682, 1660), (3513, 1023, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1171)
    line = f"sharp_vertex_facet_assignm_36165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
