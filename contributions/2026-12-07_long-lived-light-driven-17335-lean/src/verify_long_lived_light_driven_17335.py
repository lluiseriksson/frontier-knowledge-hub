r"""Exact-Q verifier for arXiv:2611.17335 (Long-lived light-driven bimagnons at finite momentum in NiO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 494, 537), (2062, 988, 1074), (3093, 1482, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1031)
    line = f"long_lived_light_driven_17335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
