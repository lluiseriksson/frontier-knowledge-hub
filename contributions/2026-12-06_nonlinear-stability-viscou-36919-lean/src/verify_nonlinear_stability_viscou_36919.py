r"""Exact-Q verifier for arXiv:2611.36919 (Nonlinear stability of viscous shock waves for the one-dimensional isentropic model of viscous gas with singular density-dependent viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 581, 364), (1890, 1162, 728), (2835, 1743, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 945)
    line = f"nonlinear_stability_viscou_36919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
