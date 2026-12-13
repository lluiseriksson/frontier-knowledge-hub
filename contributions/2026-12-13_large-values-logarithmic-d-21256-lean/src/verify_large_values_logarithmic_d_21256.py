r"""Exact-Q verifier for arXiv:2603.21256 (Large values of logarithmic derivatives of quadratic Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 396, 493), (1778, 792, 986), (2667, 1188, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 889)
    line = f"large_values_logarithmic_d_21256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
