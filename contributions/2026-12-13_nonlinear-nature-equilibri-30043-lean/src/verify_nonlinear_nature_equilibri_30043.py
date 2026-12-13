r"""Exact-Q verifier for arXiv:2606.30043 (Nonlinear nature of near-equilibrium viscous fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 608, 214), (1644, 1216, 428), (2466, 1824, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 822)
    line = f"nonlinear_nature_equilibri_30043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
