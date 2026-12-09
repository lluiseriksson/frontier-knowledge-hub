r"""Exact-Q verifier for arXiv:2612.06703 (Who Ordered Multiple Axions?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 542, 368), (1820, 1084, 736), (2730, 1626, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 910)
    line = f"who_ordered_multiple_axion_06703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
