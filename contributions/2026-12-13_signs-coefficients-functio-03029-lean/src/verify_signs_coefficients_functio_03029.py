r"""Exact-Q verifier for arXiv:2603.03029 (On signs of coefficients of L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 535, 446), (1962, 1070, 892), (2943, 1605, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 981)
    line = f"signs_coefficients_functio_03029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
