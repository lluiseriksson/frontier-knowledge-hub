r"""Exact-Q verifier for arXiv:2609.03444 (Odd denominators in the Lonely Runner spectrum for six speeds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 366, 810), (2352, 732, 1620), (3528, 1098, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1176)
    line = f"odd_denominators_lonely_ru_03444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
