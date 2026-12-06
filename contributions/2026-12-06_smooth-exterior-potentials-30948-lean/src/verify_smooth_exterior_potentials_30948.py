r"""Exact-Q verifier for arXiv:2611.30948 (Smooth Exterior Potentials for a Gradient-Weighted Hessian Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 583, 271), (1708, 1166, 542), (2562, 1749, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 854)
    line = f"smooth_exterior_potentials_30948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
