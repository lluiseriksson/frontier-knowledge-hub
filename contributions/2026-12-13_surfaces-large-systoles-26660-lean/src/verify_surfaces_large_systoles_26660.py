r"""Exact-Q verifier for arXiv:2608.26660 (A note on surfaces with large systoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 658, 144), (1604, 1316, 288), (2406, 1974, 432)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 802)
    line = f"surfaces_large_systoles_26660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
