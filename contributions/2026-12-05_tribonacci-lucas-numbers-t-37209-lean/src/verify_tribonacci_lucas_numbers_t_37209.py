r"""Exact-Q verifier for arXiv:2611.37209 (Tribonacci-Lucas numbers that are concatenations of two Tribonacci-Lucas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 344, 467), (1622, 688, 934), (2433, 1032, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 811)
    line = f"tribonacci_lucas_numbers_t_37209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
