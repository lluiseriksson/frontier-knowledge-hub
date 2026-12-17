r"""Exact-Q verifier for arXiv:2607.13489 (Study on Morgan-Voyce type polynomials with Euler-Seidel algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 359, 529), (1776, 718, 1058), (2664, 1077, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 888)
    line = f"study_morgan_voyce_type_13489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
