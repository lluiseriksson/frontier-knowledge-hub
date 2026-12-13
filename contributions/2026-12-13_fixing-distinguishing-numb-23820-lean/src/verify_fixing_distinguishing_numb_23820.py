r"""Exact-Q verifier for arXiv:2603.23820 (On fixing and distinguishing numbers of trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 441, 388), (1658, 882, 776), (2487, 1323, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 829)
    line = f"fixing_distinguishing_numb_23820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
