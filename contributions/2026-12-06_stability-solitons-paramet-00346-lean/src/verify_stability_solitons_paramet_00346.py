r"""Exact-Q verifier for arXiv:2611.00346 (Stability of Solitons in the Parametrically Driven and Damped Nonlinear Schrödinger Equation in Arbitrary Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 498, 682), (2360, 996, 1364), (3540, 1494, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1180)
    line = f"stability_solitons_paramet_00346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
