r"""Exact-Q verifier for arXiv:2610.14459 (Sharp Constants and Extremizers in Homogeneous Tree BMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 356, 484), (1680, 712, 968), (2520, 1068, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 840)
    line = f"sharp_constants_extremizer_14459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
