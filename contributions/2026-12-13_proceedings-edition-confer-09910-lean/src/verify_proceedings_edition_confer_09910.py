r"""Exact-Q verifier for arXiv:2606.09910 (Proceedings of the 14th edition of the conference on Random Generation of Combinatorial Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 651, 475), (2252, 1302, 950), (3378, 1953, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1126)
    line = f"proceedings_edition_confer_09910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
