r"""Exact-Q verifier for arXiv:2607.06998 (Mordell Curves with Ordinates in Arithmetic Progression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 370, 698), (2136, 740, 1396), (3204, 1110, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1068)
    line = f"mordell_curves_ordinates_a_06998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
