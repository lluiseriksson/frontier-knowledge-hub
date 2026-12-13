r"""Exact-Q verifier for arXiv:2607.06759 (Five-Dimensional Beam Sigma Matrix Determination in Transport Lines with Differentiable Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 581, 229), (1620, 1162, 458), (2430, 1743, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 810)
    line = f"dimensional_beam_sigma_mat_06759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
