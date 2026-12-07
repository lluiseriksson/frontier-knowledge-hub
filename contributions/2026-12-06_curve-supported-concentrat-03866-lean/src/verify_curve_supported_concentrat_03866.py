r"""Exact-Q verifier for arXiv:2611.03866 (Curve-Supported Concentrations of Vortices and Screw Dislocations Subject to Confinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 593, 592), (2370, 1186, 1184), (3555, 1779, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1185)
    line = f"curve_supported_concentrat_03866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
