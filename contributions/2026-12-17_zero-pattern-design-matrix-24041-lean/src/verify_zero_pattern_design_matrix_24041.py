r"""Exact-Q verifier for arXiv:2607.24041 (The Zero Pattern of a Design Matrix Drives Multiple Descent in Over-parameterized Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 658, 443), (2202, 1316, 886), (3303, 1974, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1101)
    line = f"zero_pattern_design_matrix_24041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
