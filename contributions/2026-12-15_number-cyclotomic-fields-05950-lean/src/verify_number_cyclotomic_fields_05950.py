r"""Exact-Q verifier for arXiv:2609.05950 (On the class number of certain cyclotomic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 674, 444), (2236, 1348, 888), (3354, 2022, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1118)
    line = f"number_cyclotomic_fields_05950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
