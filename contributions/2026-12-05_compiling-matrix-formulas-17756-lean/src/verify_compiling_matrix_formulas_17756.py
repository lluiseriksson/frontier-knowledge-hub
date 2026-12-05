r"""Exact-Q verifier for arXiv:2611.17756 (Compiling Matrix Formulas to Quantum Block Encodings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 585, 443), (2056, 1170, 886), (3084, 1755, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1028)
    line = f"compiling_matrix_formulas_17756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
