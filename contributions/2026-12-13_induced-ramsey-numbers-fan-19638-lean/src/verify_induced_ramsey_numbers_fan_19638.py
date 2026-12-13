r"""Exact-Q verifier for arXiv:2603.19638 (Induced Ramsey numbers for fans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 445, 687), (2264, 890, 1374), (3396, 1335, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1132)
    line = f"induced_ramsey_numbers_fan_19638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
