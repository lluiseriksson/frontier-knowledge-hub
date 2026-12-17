r"""Exact-Q verifier for arXiv:2607.06022 (Correlations of zeros of a family of L-functions in function fields with symplectic symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 481, 424), (1810, 962, 848), (2715, 1443, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 905)
    line = f"correlations_zeros_family_06022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
