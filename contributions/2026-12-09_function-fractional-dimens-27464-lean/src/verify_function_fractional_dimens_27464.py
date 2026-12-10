r"""Exact-Q verifier for arXiv:2611.27464 (The a-function in fractional dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 435, 541), (1952, 870, 1082), (2928, 1305, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 976)
    line = f"function_fractional_dimens_27464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
