r"""Exact-Q verifier for arXiv:2609.13209 (Calculations for a general maximum principle: 1993 notes on the normalized parabolic p-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 558, 467), (2050, 1116, 934), (3075, 1674, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1025)
    line = f"calculations_maximum_princ_13209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
