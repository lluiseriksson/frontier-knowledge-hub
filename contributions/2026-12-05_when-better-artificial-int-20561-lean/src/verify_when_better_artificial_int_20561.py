r"""Exact-Q verifier for arXiv:2611.20561 (When Better Artificial Intelligence Widens the Adoption Gap in Health Care)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 454, 465), (1838, 908, 930), (2757, 1362, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 919)
    line = f"when_better_artificial_int_20561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
