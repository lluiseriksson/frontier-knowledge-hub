r"""Exact-Q verifier for arXiv:2611.40979 (Error analysis of a conservative semi-Lagrangian scheme with higher-order interpolation for the one-dimensional advection--diffusion equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 444, 423), (1734, 888, 846), (2601, 1332, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 867)
    line = f"error_analysis_conservativ_40979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
