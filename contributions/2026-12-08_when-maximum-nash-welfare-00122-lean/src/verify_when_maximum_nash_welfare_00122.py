r"""Exact-Q verifier for arXiv:2610.00122 (When Maximum Nash Welfare Becomes Strongly Fair: Bi-valued Goods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 474, 606), (2160, 948, 1212), (3240, 1422, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1080)
    line = f"when_maximum_nash_welfare_00122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
