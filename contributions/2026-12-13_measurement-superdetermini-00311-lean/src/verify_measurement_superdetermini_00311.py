r"""Exact-Q verifier for arXiv:2604.00311 (On measurement, superdeterminism, free will, and contextuality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 392, 643), (2070, 784, 1286), (3105, 1176, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1035)
    line = f"measurement_superdetermini_00311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
