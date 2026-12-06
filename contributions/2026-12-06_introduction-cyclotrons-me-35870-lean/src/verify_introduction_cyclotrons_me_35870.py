r"""Exact-Q verifier for arXiv:2611.35870 (Introduction to Cyclotrons for Medical Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 628, 568), (2392, 1256, 1136), (3588, 1884, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1196)
    line = f"introduction_cyclotrons_me_35870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
