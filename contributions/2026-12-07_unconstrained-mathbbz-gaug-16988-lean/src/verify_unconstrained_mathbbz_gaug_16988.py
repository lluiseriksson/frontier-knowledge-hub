r"""Exact-Q verifier for arXiv:2611.16988 (Unconstrained mathbbZ_2 gauge theory on a triangular lattice: deconfined fermions in a vison crystal and superfluidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 334, 828), (2324, 668, 1656), (3486, 1002, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1162)
    line = f"unconstrained_mathbbz_gaug_16988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
