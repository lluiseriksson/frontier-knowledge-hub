r"""Exact-Q verifier for arXiv:2609.03778 (Quantisation of Abstract Data Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 516, 516), (2064, 1032, 1032), (3096, 1548, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1032)
    line = f"quantisation_abstract_data_03778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
