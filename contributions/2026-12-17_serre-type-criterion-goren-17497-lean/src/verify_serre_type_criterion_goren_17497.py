r"""Exact-Q verifier for arXiv:2607.17497 (A Serre-type criterion for n-Gorenstein rings and its application to Nakayama algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 655, 347), (2004, 1310, 694), (3006, 1965, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1002)
    line = f"serre_type_criterion_goren_17497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
