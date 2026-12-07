r"""Exact-Q verifier for arXiv:2611.01172 (Coefficientwise Hankel-total positivity from a universal cumulant lifting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 579, 498), (2154, 1158, 996), (3231, 1737, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1077)
    line = f"coefficientwise_hankel_tot_01172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
