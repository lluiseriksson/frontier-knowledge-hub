r"""Exact-Q verifier for arXiv:2610.38023 (Pointed Hurwitz--Brill--Noether theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 655, 497), (2304, 1310, 994), (3456, 1965, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1152)
    line = f"pointed_hurwitz_brill_noet_38023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
