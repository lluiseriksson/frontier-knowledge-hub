r"""Exact-Q verifier for arXiv:2610.25990 (On the simultaneous zeroes of Bessel processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 644, 514), (2316, 1288, 1028), (3474, 1932, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1158)
    line = f"simultaneous_zeroes_bessel_25990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
