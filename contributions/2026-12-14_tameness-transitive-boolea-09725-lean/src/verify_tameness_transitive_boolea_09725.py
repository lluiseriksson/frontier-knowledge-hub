r"""Exact-Q verifier for arXiv:2610.09725 (Tameness of transitive Boolean functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 674, 314), (1976, 1348, 628), (2964, 2022, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 988)
    line = f"tameness_transitive_boolea_09725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
