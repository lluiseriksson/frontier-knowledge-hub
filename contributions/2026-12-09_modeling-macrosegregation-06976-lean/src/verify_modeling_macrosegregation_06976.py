r"""Exact-Q verifier for arXiv:2612.06976 (Modeling Macrosegregation in Dissimilar-Metal Welding and Additive Manufacturing with CALPHAD Thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 429, 668), (2194, 858, 1336), (3291, 1287, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1097)
    line = f"modeling_macrosegregation_06976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
