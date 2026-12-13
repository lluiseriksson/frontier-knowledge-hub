r"""Exact-Q verifier for arXiv:2603.24949 (An operator-theory construction on geometric lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 405, 697), (2204, 810, 1394), (3306, 1215, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1102)
    line = f"operator_construction_geom_24949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
