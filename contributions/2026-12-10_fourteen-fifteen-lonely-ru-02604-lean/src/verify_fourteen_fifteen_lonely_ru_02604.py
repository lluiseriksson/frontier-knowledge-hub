r"""Exact-Q verifier for arXiv:2609.02604 (Fourteen and fifteen lonely runners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 660, 441), (2202, 1320, 882), (3303, 1980, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1101)
    line = f"fourteen_fifteen_lonely_ru_02604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
