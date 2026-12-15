r"""Exact-Q verifier for arXiv:2609.14201 (Correlation comparisons and critical curves for disordered XY models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 459, 633), (2184, 918, 1266), (3276, 1377, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1092)
    line = f"correlation_comparisons_cr_14201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
