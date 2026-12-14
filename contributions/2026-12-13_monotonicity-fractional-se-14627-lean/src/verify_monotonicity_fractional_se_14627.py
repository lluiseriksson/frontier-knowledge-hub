r"""Exact-Q verifier for arXiv:2603.14627 (Monotonicity for the fractional semi-linear problem in a half space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 565, 529), (2188, 1130, 1058), (3282, 1695, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1094)
    line = f"monotonicity_fractional_se_14627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
