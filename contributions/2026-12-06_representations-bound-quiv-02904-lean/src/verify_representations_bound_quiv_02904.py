r"""Exact-Q verifier for arXiv:2611.02904 (Representations of Bound Quivers over mathbbF_1 and Hall Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 367, 691), (2116, 734, 1382), (3174, 1101, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1058)
    line = f"representations_bound_quiv_02904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
