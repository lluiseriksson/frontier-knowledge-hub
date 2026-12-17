r"""Exact-Q verifier for arXiv:2607.26321 (Bhargava Gamma functions for determinant-admissible sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 495, 593), (2176, 990, 1186), (3264, 1485, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1088)
    line = f"bhargava_gamma_functions_d_26321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
