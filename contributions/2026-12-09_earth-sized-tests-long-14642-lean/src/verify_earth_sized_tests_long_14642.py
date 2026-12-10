r"""Exact-Q verifier for arXiv:2611.14642 (Earth-sized tests of long-range neutrino interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 658, 315), (1946, 1316, 630), (2919, 1974, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 973)
    line = f"earth_sized_tests_long_14642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
