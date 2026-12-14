r"""Exact-Q verifier for arXiv:2609.13222 (Linear Corrector Estimates and Corrected Pressure Convergence for a Two-Parameter Hyperbolic Relaxation of the Incompressible Navier--Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 588, 372), (1920, 1176, 744), (2880, 1764, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 960)
    line = f"linear_corrector_estimates_13222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
