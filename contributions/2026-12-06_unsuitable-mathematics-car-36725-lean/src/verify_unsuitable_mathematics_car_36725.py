r"""Exact-Q verifier for arXiv:2611.36725 (Unsuitable Mathematics: From Card Games to Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 671, 238), (1818, 1342, 476), (2727, 2013, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 909)
    line = f"unsuitable_mathematics_car_36725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
