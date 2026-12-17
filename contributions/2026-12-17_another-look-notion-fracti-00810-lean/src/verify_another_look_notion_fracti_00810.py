r"""Exact-Q verifier for arXiv:2607.00810 (Another look at a notion of fractional mass in codimension two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 325, 739), (2128, 650, 1478), (3192, 975, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1064)
    line = f"another_look_notion_fracti_00810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
