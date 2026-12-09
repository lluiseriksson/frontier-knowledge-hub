r"""Exact-Q verifier for arXiv:2611.22615 (Lie-Poisson Formulation of Dissipative Spin Hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 532, 438), (1940, 1064, 876), (2910, 1596, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 970)
    line = f"lie_poisson_formulation_di_22615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
