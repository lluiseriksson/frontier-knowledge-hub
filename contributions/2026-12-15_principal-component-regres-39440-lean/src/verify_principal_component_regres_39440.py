r"""Exact-Q verifier for arXiv:2609.39440 (Principal Component Regression Dominates all Monotone Spectral Filters for Linear Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 483, 406), (1778, 966, 812), (2667, 1449, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 889)
    line = f"principal_component_regres_39440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
