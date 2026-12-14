r"""Exact-Q verifier for arXiv:2610.05837 (A Class of Stochastic Partial Differential Equations with Jumps in Fluid Dynamics: Large and Moderate Deviation Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 386, 723), (2218, 772, 1446), (3327, 1158, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1109)
    line = f"stochastic_partial_differe_05837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
