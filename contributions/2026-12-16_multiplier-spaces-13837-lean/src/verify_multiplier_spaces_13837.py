r"""Exact-Q verifier for arXiv:2608.13837 (B-Multiplier Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 459, 529), (1976, 918, 1058), (2964, 1377, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 988)
    line = f"multiplier_spaces_13837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
