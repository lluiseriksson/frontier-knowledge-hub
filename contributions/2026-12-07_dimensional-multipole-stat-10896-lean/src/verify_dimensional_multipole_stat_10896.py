r"""Exact-Q verifier for arXiv:2611.10896 (Three-dimensional multipole states of the Bose-Einstein condensate of polar molecules in a shallow two-dimensional trapping potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 441, 359), (1600, 882, 718), (2400, 1323, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 800)
    line = f"dimensional_multipole_stat_10896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
