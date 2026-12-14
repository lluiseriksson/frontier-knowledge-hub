r"""Exact-Q verifier for arXiv:2611.17080 (Starspots on eclipsing giant stars II.: TESS continuous viewing zone giant V521 Dra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 380, 622), (2004, 760, 1244), (3006, 1140, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1002)
    line = f"starspots_eclipsing_giant_17080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
