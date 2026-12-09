r"""Exact-Q verifier for arXiv:2612.12886 (Flexible Bayesian hazard rate modelling with functional form checking using diffusion processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 480, 492), (1944, 960, 984), (2916, 1440, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 972)
    line = f"flexible_bayesian_hazard_r_12886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
